## 此仓库用于学习 cellranger 源码
> 备注： 源码为 cellranger v10.0.0 的，但是 python 的 so 文件拷贝自 cellranger 9.0.1。
> so 文件：`find lib/python -name "*.so"`，如果 so 文件出问题，可以在 cellranger 编译好的软件目录中进行查找替换。 

### 调试 cellranger python 代码

准备 python 环境，使用 uv 构建，uv 安装：https://docs.astral.sh/uv/getting-started/installation/。
```bash
uv sync
```

举例调试 cellranger barcode rank 的绘图代码

1. 先运行 cellranger，获取所需的中间文件。（cellranger 使用 martian lang 作为管道语言）

```bash
set -e

fq_dir="NSCLC_tumor/vdj_v1_hs_nsclc_5gex_fastqs"

export MROFLAGS="--vdrmode=disable"
cellranger count --id=nsclc_count \
      --transcriptome=/fastdata/biodata/reference/human/refdata-gex-GRCh38-2024-A \
      --fastqs=$fq_dir \
      --create-bam=true \
      --sample=vdj_v1_hs_nsclc_5gex \
      --localcores=32 \
      --localmem=56
```

注意 MROFLAGS 设置 `vdrmode` 为 disable，这样可以保留 martian 运行过程中的中间文件用于调试。

2. 调试 barcode_rank 相关的 python 代码，查看 `lib/python/test_plot_barcode_rank.py`

cellranger 输出目录 `SC_RNA_COUNTER_CS` 可以找到所需的输入文件。

### VDJ 整体流程调试

运行 vdj 流程时，设置 `export MROFLAGS="--vdrmode=disable"`

然后参考 `[debug_vdj.py](debug_vdj.py)` 文件进行调试。