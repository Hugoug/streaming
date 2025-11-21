# -*- coding: utf-8 -*-

from odoo import models, fields, api, exceptions
from datetime import datetime, date
from dateutil.relativedelta import relativedelta


class Usuario(models.Model):
    _name = 'streaming.usuario'
    _description = 'Define los atributos de un usuario'
    _rec_name = 'nombreUsuario'

    # Atributos
    nombreUsuario = fields.Char(string='Nombre usuario', required=True)
    fechaNacimiento = fields.Date(string='Fecha de nacimiento', required=True)
    mayorDeEdad = fields.Boolean(string='¿Mayor de edad?', compute='_compute_mayor_de_edad', store=True)
    direccion = fields.Char(string= 'Dirección')

    # Relación entre tabla
    pelicula_ids = fields.Many2many('streaming.pelicula', string= 'Películas Vistas')

    @api.depends('fechaNacimiento')
    def _compute_mayor_de_edad(self):
        hoy = date.today()
        for usuario in self:
            if usuario.fechaNacimiento:
                diferencia = relativedelta(hoy, usuario.fechaNacimiento)
                usuario.mayorDeEdad = diferencia.years >= 18
            else:
                usuario.mayorDeEdad = False

    # Validación de edad
    @api.constrains('fechaNacimiento')
    def _check_mayor_de_edad(self):
        hoy = date.today()
        for usuario in self:
            if usuario.fechaNacimiento:
                diferencia = relativedelta(hoy, usuario.fechaNacimiento)
                if (diferencia.years < 18):
                    raise exceptions.ValidationError("El usuario debe ser mayor de edad para registrarse.")


class Pelicula(models.Model):
    _name = 'streaming.pelicula'
    _description = 'Define los atributos de una pelicula'
    _rec_name = 'nombrePelicula'

    # Atributos
    nombrePelicula = fields.Char(string='Nombre pelicula', required=True)
    fechaPelicula = fields.Datetime(string='Estreno:', required=True)
    categoriaPelicula = fields.Char(string='Categoria pelicula')
    
    # Relación entre tabla
    valoracion_ids = fields.One2many('streaming.valoracion', 'pelicula_id', string= 'Valoraciones')

    # Validación de fecha de estreno
    @api.constrains('fechaPelicula')
    def _checkFechaEstreno(self):
        ahora = datetime.now()
        for pelicula in self:
            if pelicula.fechaPelicula and fields.Datetime.from_string(pelicula.fechaPelicula) < ahora:
                raise exceptions.ValidationError("La fecha y hora de la película debe ser posterior a la actual.")


class Valoracion(models.Model):
    _name = 'streaming.valoracion'
    _description = 'Define los atributos de una valoracion'

    # Atributos
    puntuacion = fields.Selection([
        ('1', '1 - Pésima'),
        ('2', '2 - Mala'),
        ('3', '3 - Regular'),
        ('4', '4 - Buena'),
        ('5', '5 - Excelente')
    ], string='Puntuación', required=True)
    
    fechaValoracion = fields.Datetime(string='Fecha y hora de la valoración', default=fields.Datetime.now, required=True)
    comentario = fields.Text(string='Comentario opcional')

    # Relación entre tabla
    usuario_id = fields.Many2one('streaming.usuario', string= 'Usuario', required=True)
    pelicula_id = fields.Many2one('streaming.pelicula', string= 'Película', required=True)

    # Validacion fecha de valoración   
    @api.constrains('fechaValoracion')
    def _check_fechaValoracion(self):
        hoy = date.today()
        for valoracion in self:
            if valoracion.fechaValoracion and fields.Datetime.from_string(valoracion.fechaValoracion).date() != hoy:
                raise exceptions.ValidationError("La valoración debe registrarse en la fecha actual del sistema.")

# class streaming(models.Model):
#     _name = 'streaming.streaming'
#     _description = 'streaming.streaming'

#     name = fields.Char()
#     value = fields.Integer()
#     value2 = fields.Float(compute="_value_pc", store=True)
#     description = fields.Text()
#
#     @api.depends('value')
#     def _value_pc(self):
#         for record in self:
#             record.value2 = float(record.value) / 100

