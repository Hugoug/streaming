# -*- coding: utf-8 -*-

from odoo import models, fields, api

class Usuario(models.Model):
    _name = 'streaming.usuario'
    _description = 'Define los atributos de un usuario'
    _rec_name = 'nombreUsuario'

    # Atributos
    nombreUsuario = fields.Char(string='Nombre usuario', required=True)
    dniUsuario = fields.Char(string='DNI', required=True)
    fechaNacimiento = fields.Date(string='Fecha de nacimiento', required=True, default=fields.Date.today)
    mayorDeEdad = fields.Boolean(string='Si', default=True)
    direccion = fields.Char(string= 'Dirección')
    # Relación entre tabla

class Pelicula(models.Model):
    _name = 'streaming.pelicula'
    _description = 'Define los atributos de una pelicula'
    _rec_name = 'nombrePelicula'

    # Atributos
    nombrePelicula = fields.Char(string='Nombre pelicula', required=True)
    categoriaPelicula = fields.Char(string='Categoria pelicula')
    diaHoraPleilcula = fields.DateTime(string='Estreno:')

    # Relación entre tabla

class Valoracion(models.Model):
    _name = 'streaming.valoracion'
    _description = 'Define los atributos de una valoracion'
    _rec_name = 'nombreValoracion'

    # Atributos
    nombreValoracion = fields.Char(string='Nombre valoracion', required=True)

    # Relación entre tabla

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

