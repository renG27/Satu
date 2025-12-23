# -*- coding: utf-8 -*-
from odoo import models, fields, _
from odoo.exceptions import UserError

class DjbcStockPicking(models.Model):
    _inherit = 'stock.picking'

    djbc_docs_id = fields.Many2one('djbc.docs', string='DJBC Document')

    # New State for DJBC flow
    djbc_state = fields.Selection([
        ('djbc_draft', 'DJBC Draft'),
        ('djbc_submitted', 'DJBC Submitted')
    ], string='Status DJBC', default='djbc_draft', copy=False, tracking=True)

    # Related fields
    jenis_dok_bc = fields.Char(
        string='Jenis Dokumen',
        related='djbc_docs_id.jenis_dok.code',
        readonly=True,
        store=True
    )
    tgl_dok_bc = fields.Date(
        string='Tanggal Dokumen',
        related='djbc_docs_id.tgl_dok',
        readonly=True,
        store=True
    )

    def _create_backorder(self):
        backorders = super()._create_backorder()
        if backorders:
            # Reset both the doc and the state for backorders
            backorders.write({
                "djbc_docs_id": False,
                "djbc_state": "djbc_draft"
            })
        return backorders

    # --- NEW ACTIONS ---

    def action_djbc_submit(self):
        for picking in self:
            # 1. Check if this is NOT an Internal Transfer
            if picking.picking_type_code != 'internal':
                
                # 2. If not internal, enforce that DJBC Document is filled
                if not picking.djbc_docs_id:
                    raise UserError(_("You cannot submit to DJBC without selecting a Document first."))
            
            # 3. Update state
            picking.write({'djbc_state': 'djbc_submitted'})

    def action_djbc_reset(self):
        # This is restricted by XML groups, but good to have safety here too logic-wise
        self.write({'djbc_state': 'djbc_draft'})