---
title: 商混erp存在sql注入
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: 商混erp
published: '2024-09-16'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/O7-96j3LmFQvTU94nd-ALl37BDTuGF3hnPMMyyhVa2sHbgvfcPpeH8resCI1Hy5HyUmM
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E5%95%86%E6%B7%B7ERP/%E5%95%86%E6%B7%B7ERP%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3StockreceiveEdit.aspx%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://ddpoc.com/DVB-2024-8196.html
- https://cn-sec.com/archives/2604833.html
- https://www.ddpoc.com/DVB-2024-6134.html
- https://cn-sec.com/archives/3655449.html
- https://www.ddpoc.com/DVB-2023-5131.html
- https://cn-sec.com/archives/3208639.html
- https://github.com/gobysec/GobyVuls/blob/master/SQL_injection_exists_on_Lotus_ERP_DictionaryEdit.aspx_pag.md
- https://cn-sec.com/archives/3217376.html
---

# 商混erp存在sql注入

> 数据来源：[BiuPoC](https://poc.biu.life/ti/O7-96j3LmFQvTU94nd-ALl37BDTuGF3hnPMMyyhVa2sHbgvfcPpeH8resCI1Hy5HyUmM) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：商混erp
- **收录日期**：2024-09-16
- **PoC 状态**：Not yet public

## 描述

杭州荷花软件有限公司开发的商混ERP系统。这套系统主要是处理建筑公司或者各项工程的搅拌站管理，内部含有销售模块、生产管理模块、实验室模块、人员管理等。该系统存在sql注入漏洞，可获取数据库数据

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E5%95%86%E6%B7%B7ERP/%E5%95%86%E6%B7%B7ERP%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3StockreceiveEdit.aspx%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://ddpoc.com/DVB-2024-8196.html
- https://cn-sec.com/archives/2604833.html
- https://www.ddpoc.com/DVB-2024-6134.html
- https://cn-sec.com/archives/3655449.html
- https://www.ddpoc.com/DVB-2023-5131.html
- https://cn-sec.com/archives/3208639.html
- https://github.com/gobysec/GobyVuls/blob/master/SQL_injection_exists_on_Lotus_ERP_DictionaryEdit.aspx_pag.md
- https://cn-sec.com/archives/3217376.html
