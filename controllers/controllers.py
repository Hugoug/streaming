# -*- coding: utf-8 -*-
# from odoo import http


# class Streaming(http.Controller):
#     @http.route('/streaming/streaming', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/streaming/streaming/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('streaming.listing', {
#             'root': '/streaming/streaming',
#             'objects': http.request.env['streaming.streaming'].search([]),
#         })

#     @http.route('/streaming/streaming/objects/<model("streaming.streaming"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('streaming.object', {
#             'object': obj
#         })

