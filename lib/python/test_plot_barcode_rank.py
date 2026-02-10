from __future__ import annotations
import h5py
import cellranger.constants as cr_constants
import cellranger.utils as cr_utils
import cellranger.rna.library as rna_library

from cellranger.multi.barcode_rank_plots import get_barcode_rank_json

gex_prefix = rna_library.get_library_type_metric_prefix(
    rna_library.GENE_EXPRESSION_LIBRARY_TYPE
)
genome = rna_library.MULTI_REFS_PREFIX

gex_key = cr_utils.format_barcode_summary_h5_key(
    gex_prefix,
    genome,
    cr_constants.TRANSCRIPTOME_REGION,
    cr_constants.CONF_MAPPED_DEDUPED_READ_TYPE,
)


cell_barcodes = cr_utils.get_cell_associated_barcode_set(
    "nsclc_count/SC_RNA_COUNTER_CS/SC_MULTI_CORE/MULTI_GEM_WELL_PROCESSOR/COUNT_GEM_WELL_PROCESSOR/_BASIC_SC_RNA_COUNTER/FILTER_BARCODES/fork0/join-uf2918975cd/files/filtered_barcodes.csv"
)

with h5py.File(
    "nsclc_count/SC_RNA_COUNTER_CS/SC_MULTI_CORE/MULTI_GEM_WELL_PROCESSOR/COUNT_GEM_WELL_PROCESSOR/_BASIC_SC_RNA_COUNTER/_MATRIX_COMPUTER/WRITE_BARCODE_SUMMARY/fork0/files/barcode_summary.h5",
    "r",
) as h5:
    barcode_summary = h5
    json = get_barcode_rank_json(
        lib_type=rna_library.GENE_EXPRESSION_LIBRARY_TYPE,
        cell_barcodes=cell_barcodes,
        barcode_summary=barcode_summary,
        genomes=[genome],
        restrict_barcodes=None,
    )
