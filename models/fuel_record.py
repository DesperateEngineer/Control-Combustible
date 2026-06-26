from odoo import models, fields, api

class FuelRecord(models.Model):
    _name = 'fuel.record'
    _description = 'Registro de Carga de Combustible'
    _order = 'date_time desc'

    name = fields.Char(string='Referencia (Ticket o Folio)', required=True)
    date_time = fields.Datetime(string='Fecha y Hora', default=fields.Datetime.now, required=True)
    gas_station_branch = fields.Char(string='Sucursal de Gasolinera', required=True)
    
    vehicle = fields.Selection([
        ('vehiculo_1', 'Nissan NP300 - UZ-1234'),
        ('vehiculo_2', 'Ford Ranger - UZ-5678'),
        ('vehiculo_3', 'Chevrolet Aveo - UZ-9012')
    ], string='Vehículo', required=True)
    
    fuel_type = fields.Selection([
        ('gasolina', 'Gasolina'),
        ('diesel', 'Diésel'),
        ('gas_lp', 'Gas LP')
    ], string='Tipo de Combustible', required=True)

    odometer_before = fields.Float(string='Odómetro Antes de Carga', required=True)
    odometer_after = fields.Float(string='Odómetro Después de Carga', required=True)
    liters_loaded = fields.Float(string='Litros Cargados', required=True)
    
    cost_per_liter = fields.Float(string='Costo por Litro')
    total_cost = fields.Float(string='Costo Total (Día)', compute='_compute_total_cost', store=True)

    # Campos de imagen para la evidencia fotográfica
    photo_ticket = fields.Image(string='Foto del Ticket', max_width=1024, max_height=1024)
    photo_odometer = fields.Image(string='Foto del Odómetro', max_width=1024, max_height=1024)
    photo_pump = fields.Image(string='Foto de la Bomba', max_width=1024, max_height=1024)

    @api.depends('liters_loaded', 'cost_per_liter')
    def _compute_total_cost(self):
        for record in self:
            record.total_cost = record.liters_loaded * record.cost_per_liter