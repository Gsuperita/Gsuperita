# 早期肝癌的分子分型
Molecular subtypes of early liver cancer

我们把蛋白质组和转录组数据放在一起，研究乙肝相关早期肝细胞癌的分子亚型及候选标志物。

We combined proteomic and transcriptomic data to characterize molecular subtypes and identify candidate biomarkers in early-stage HBV-related hepatocellular carcinoma.

## 图表导读 · Evidence guide

| 分析 · Analysis | PDF | XLSX |
| --- | --- | --- |
| 队列筛选与特征 · Cohort selection and characteristics | Fig. S1 | S1 |
| 差异蛋白 · Differentially expressed proteins | — | S2 |
| 分型与表达模式 · Clustering and expression patterns | Figs. S2–S3 | — |
| 基因集富集 · Gene set enrichment | — | S3–S6 |
| 敏感性分析 · Sensitivity analysis | Fig. S4 | S7 |
| 关键基因 · Hub genes | — | S8 |
| 化合物与作用机制 · CMap and mechanisms of action | Fig. S5 | S9 |

## 查找基因 · Gene lookup

打开 [hub-genes.tsv](./hub-genes.tsv)，搜索 `CPS1`。它在原表 S8 的 `metadata_A-OS` 列第 3 行。同一基因出现在多个列表时，每次出现都单独保留。

Search [the index](./hub-genes.tsv) for `CPS1` to locate it in row 3 of `metadata_A-OS`. Each occurrence has its own row. The index preserves the published lists without re-ranking genes.

下载下方 XLSX，在同一目录运行 [生成脚本](./build_index.py)。  
Download the workbook and script into the same directory, then run the following commands to rebuild the index.

```bash
python -m pip install openpyxl
python build_index.py pr5c00828_si_002.xlsx
```

索引改编自下方论文的表 S8。The index is adapted from Table S8 by Ying Ge et al. under [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/).

## 论文 · Publication

*Journal of Proteome Research* · 2025 · 第一作者 · First author

[Proteomic and Transcriptomic Analyses Define Molecular Subtypes, Identify Biomarkers, and Suggest Potential Therapeutic Agent for Early-Stage HBV-Related Hepatocellular Carcinoma](https://doi.org/10.1021/acs.jproteome.5c00828)

## 补充材料 · Supporting information

Ying Ge et al. · Journal of Proteome Research (2025) · [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/)

- [补充文件 · PDF](./pr5c00828_si_001.pdf) · [来源 · ACS Figshare](https://doi.org/10.1021/acs.jproteome.5c00828.s001) · 原件 · Unmodified
- [补充表格 · XLSX, 27 MB](https://ndownloader.figshare.com/files/59301504) · [来源 · ACS Figshare](https://doi.org/10.1021/acs.jproteome.5c00828.s002)

[← 全部研究 · All projects](./README.md)
