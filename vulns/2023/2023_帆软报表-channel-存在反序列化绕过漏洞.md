---
title: 帆软报表 /channel 存在反序列化绕过漏洞
cve: ''
severity: 严重
type: 反序列化漏洞
vendor: 帆软
product: 帆软FineReport报表
published: '2023-08-09'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/hM2wAWq2dwJ9M6wE3aa5k6r1rSrrZPMtE_gghCpFpgQbKUmhpMuPljllpvIUE_7AKndYlY1pH05TA6NEIKLksCttFPh0shB2Ol-VcR83fA
references:
- https://stack.chaitin.com/vuldb/detail/551b68d5-2e74-4bd2-b779-3eef80ace52d
- https://github.com/7wkajk/Frchannel
- https://blog.csdn.net/qq_51295677/article/details/131789320
- https://help.fanruan.com/finereport/edition-view-64033-0.html
- https://ddpoc.com/DVB-2024-7851.html
- https://blog.csdn.net/lostnerv/article/details/132493086
- https://zhuanlan.zhihu.com/p/4179583157
- https://github.com/emadshanab/goby-POC3/blob/master/2023HW/2023.8.15/%E5%B8%86%E8%BD%AF%E6%8A%A5%E8%A1%A8channel%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.py
- https://help.fanruan.com/finereport/edition-view-56151-32.html
---

# 帆软报表 /channel 存在反序列化绕过漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/hM2wAWq2dwJ9M6wE3aa5k6r1rSrrZPMtE_gghCpFpgQbKUmhpMuPljllpvIUE_7AKndYlY1pH05TA6NEIKLksCttFPh0shB2Ol-VcR83fA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：反序列化漏洞
- **影响产品**：帆软FineReport报表
- **收录日期**：2023-08-09
- **PoC 状态**：Not yet public

## 描述

帆软报表和帆软BI channel 接口存在反序列化漏洞，2023-07-21之前的 FineReport10.0/11.0、FineBI5.1 系列均受影响

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/551b68d5-2e74-4bd2-b779-3eef80ace52d
- https://github.com/7wkajk/Frchannel
- https://blog.csdn.net/qq_51295677/article/details/131789320
- https://help.fanruan.com/finereport/edition-view-64033-0.html
- https://ddpoc.com/DVB-2024-7851.html
- https://blog.csdn.net/lostnerv/article/details/132493086
- https://zhuanlan.zhihu.com/p/4179583157
- https://github.com/emadshanab/goby-POC3/blob/master/2023HW/2023.8.15/%E5%B8%86%E8%BD%AF%E6%8A%A5%E8%A1%A8channel%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.py
- https://help.fanruan.com/finereport/edition-view-56151-32.html
