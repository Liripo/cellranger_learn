from pathlib import Path
import json
from types import SimpleNamespace
from stages.vdj.vdj_preflight import run_preflight_checks


class Args(SimpleNamespace):
    def __getattr__(self, name):
        return None


def load_args(_args_file):
    with open(_args_file, "r") as f:
        data = json.load(f)

    return Args(**data)


martain_outdir = Path("cellranger_vdj_outdir/SC_VDJ_ASSEMBLER_CS")

# SC_VDJ_ASSEMBLER_CS 的运行步骤如下：
# 1. VDJ_PREFLIGHT_LOCAL - 本地预检查
# 2. VDJ_PREFLIGHT - 预检查
# 3. _STRUCTIFY - 结构化输入
# 4. FULL_VDJ_INPUTS - 处理 VDJ 输入
# 5. SC_MULTI_CORE - 核心多模态处理（包含 VDJ 组装）
# 6. BUILD_VDJ_OUTPUTS_CS - 构建 VDJ 输出
# 7. PICK_VDJ_OUTS - 选择 VDJ 输出


##################
#  SC_MULTI_CORE 运行流程
# 1. MULTI_CHEMISTRY_DETECTOR - 检测 GEX 和 VDJ 文库的化学方法
# 2. CREATE_MULTI_GRAPH - 创建多图结构（样本/库关系）
# 3. SPLIT_VDJ_INPUTS - 拆分 VDJ 输入为 T细胞、T-GD、B细胞
# 4. MAKE_FULL_CONFIG - 生成完整配置
# 5. MULTI_GEM_WELL_PROCESSOR - 核心处理模块：
#    - GEX 计数 (BASIC_COUNTER)
#    - VDJ 组装 (VDJ_T/VDJ_T_GD/VDJ_B assembler)
#    - CRISPR/Antibody 分析
# 6. STRUCTIFY_PER_SAMPLE_OUTS - 整理每个样本的输出
# 7. DISABLE_FEATURE_STAGES / DISABLE_MULTI_CORE_STAGES - 根据配置禁用特定阶段
# 8. COUNT_ANALYZER - 计数分析（per-sample + library-level）
# 9. CELL_ANNOTATION_SERVICE - 细胞类型注释（样本级 + 库级）
# 10. SAMPLE_REPORTER / MULTI_REPORTER - 生成报告（Cloupe、metrics）
# 11. PICK_BEAM_ANALYZER - VDJ BEAM 分析
# 12. COPY_VDJ_REFERENCE - 复制 VDJ 参考
# 13. WRITE_MULTI_WEB_SUMMARY - 生成 Web 摘要和 QC 报告


########################
#  1. VDJ_PREFLIGHT 调试
args = load_args(martain_outdir / "VDJ_PREFLIGHT_LOCAL/fork0/join/_args")

run_preflight_checks(args)
