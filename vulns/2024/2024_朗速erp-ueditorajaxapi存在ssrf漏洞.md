---
title: 朗速ERP UEditorAjaxApi存在SSRF漏洞
cve: ''
severity: 高危
type: SSRF
vendor: ''
product: 朗速ERP
published: '2024-12-30'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/_ATyTcEThZ2rpDh3tvWzgf9FlADEggQZqTBHs-m8_dimepnfeiR9kuzg0fDdCluMQq1iBdGQo-V2pkp2q33ohkR4Uw
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E6%9C%97%E9%80%9FERP/%E6%9C%97%E9%80%9FERP%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3UEditorAjaxApi.ashx%E5%AD%98%E5%9C%A8SSRF%E6%BC%8F%E6%B4%9E.md
- https://www.ddpoc.com/DVB-2024-8669.html
- https://blog.csdn.net/jd_cx/article/details/148267565
- https://www.tutusec.com/1312.html
- https://cn-sec.com/archives/3568780.html
- https://avd.aliyun.com/detail?id=AVD-2025-1646
- https://www.secevery.com/toBugInfo?id=1875141283813310466
---

# 朗速ERP UEditorAjaxApi存在SSRF漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/_ATyTcEThZ2rpDh3tvWzgf9FlADEggQZqTBHs-m8_dimepnfeiR9kuzg0fDdCluMQq1iBdGQo-V2pkp2q33ohkR4Uw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SSRF
- **影响产品**：朗速ERP
- **收录日期**：2024-12-30
- **PoC 状态**：Not yet public

## 描述

郎速ERP是一款功能强大的企业资源计划(ERP)软件，专为中小企业量身打造，旨在帮助企业优化管理流程、提升运营效率。不仅适用于制造业，还广泛适用于零售、物流、服务等多个行业。例如，在制造业中，通过生产计划、物料需求计划等功能，提升生产效率和降低生产成本;在零售业中，通过库存管理只、销售管理等功能，提高库存周转率和销售效率:在物流业中，通过运输管理、仓储管理等功能，提升物流运作效率和服务质量;在服务业中，通过客户关系管理、项目管理等功能，提升服务质量和客户满意度。朗速ERPUEditorAjaxApi存在SSRF漏洞,攻击者可以根据该漏洞在VPS上构造恶意文件，使服务器访问并下载文件到本地，进而控制服务器权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E6%9C%97%E9%80%9FERP/%E6%9C%97%E9%80%9FERP%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3UEditorAjaxApi.ashx%E5%AD%98%E5%9C%A8SSRF%E6%BC%8F%E6%B4%9E.md
- https://www.ddpoc.com/DVB-2024-8669.html
- https://blog.csdn.net/jd_cx/article/details/148267565
- https://www.tutusec.com/1312.html
- https://cn-sec.com/archives/3568780.html
- https://avd.aliyun.com/detail?id=AVD-2025-1646
- https://www.secevery.com/toBugInfo?id=1875141283813310466
