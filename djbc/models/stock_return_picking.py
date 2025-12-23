# -*- coding: utf-8 -*-
from odoo import models

class DjbcStockReturnPicking(models.TransientModel):
    _inherit = 'stock.return.picking'

    def _create_returns(self):
        # 1. Jalankan logic standar Odoo (return tuple)
        new_picking_id, pick_type_id = super(DjbcStockReturnPicking, self)._create_returns()

        # 2. Cek apakah picking baru berhasil dibuat
        if new_picking_id:
            new_picking = self.env['stock.picking'].browse(new_picking_id)
            
            # 3. RESET DATA:
            # - Kosongkan link dokumen BC lama
            # - Reset state DJBC kembali ke Draft
            new_picking.write({
                'djbc_docs_id': False,
                'djbc_state': 'djbc_draft'
            })
        
        return new_picking_id, pick_type_id