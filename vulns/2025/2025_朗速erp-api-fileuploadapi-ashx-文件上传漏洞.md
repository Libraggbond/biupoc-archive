---
title: 朗速ERP /Api/FileUploadApi.ashx 文件上传漏洞
cve: ''
severity: 严重
type: 文件上传
vendor: ''
product: 朗速ERP
published: '2025-01-03'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/XJgw19b0iNAEyB5zy_8zp9TAtp_Az9YRuAm9Sz4fyyDRpKAd1Kv2T1_2IYfHXQYZpVQO2Xf7ij-EBMmNuAqaQ39qRRD-2kiNfhJjTB4
references:
- https://github.com/adysec/POC/blob/main/wpoc/%E6%9C%97%E9%80%9FERP/%E6%9C%97%E9%80%9FERP%E7%B3%BB%E7%BB%9FFileUploadApi.ashx%E5%AD%98%E5%9C%A8%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/user_hs/article/details/144821029
- https://www.cnblogs.com/0neOr2eR0/p/18710054
- https://cn-sec.com/archives/3719190.html
- https://avd.aliyun.com/detail?id=AVD-2025-1646
- https://www.tutusec.com/1200.html
- https://download.csdn.net/blog/column/12845133/144752846
- https://cve.imfht.com/detail/CVE-2025-1165
- https://avd.aliyun.com/detail?id=AVD-2025-2705
- https://cn-sec.com/archives/tag/%E6%9C%97%E9%80%9FERP
---

# 朗速ERP /Api/FileUploadApi.ashx 文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/XJgw19b0iNAEyB5zy_8zp9TAtp_Az9YRuAm9Sz4fyyDRpKAd1Kv2T1_2IYfHXQYZpVQO2Xf7ij-EBMmNuAqaQ39qRRD-2kiNfhJjTB4) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件上传
- **影响产品**：朗速ERP
- **收录日期**：2025-01-03
- **PoC 状态**：Not yet public

## 描述

朗速ERP是一款功能强大的企业资源计划（ERP）软件，专为中小企业量身打造，旨在帮助企业优化管理流程、提升运营效率。不仅适用于制造业，还广泛适用于零售、物流、服务等多个行业。例如，在制造业中，通过生产计划、物料需求计划等功能，提升生产效率和降低生产成本；在零售业中，通过库存管理、销售管理等功能，提高库存周转率和销售效率；在物流业中，通过运输管理、仓储管理等功能，提升物流运作效率和服务质量；在服务业中，通过客户关系管理、项目管理等功能，提升服务质量和客户满意度。朗速ERP FileUploadApi.ashx 接口存在文件上传漏洞，未经身份验证的攻击者可通过该漏洞在服务器端任意执行代码，写入后门，获取服务器权限，进而控制整个 web 服务器。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/adysec/POC/blob/main/wpoc/%E6%9C%97%E9%80%9FERP/%E6%9C%97%E9%80%9FERP%E7%B3%BB%E7%BB%9FFileUploadApi.ashx%E5%AD%98%E5%9C%A8%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/user_hs/article/details/144821029
- https://www.cnblogs.com/0neOr2eR0/p/18710054
- https://cn-sec.com/archives/3719190.html
- https://avd.aliyun.com/detail?id=AVD-2025-1646
- https://www.tutusec.com/1200.html
- https://download.csdn.net/blog/column/12845133/144752846
- https://cve.imfht.com/detail/CVE-2025-1165
- https://avd.aliyun.com/detail?id=AVD-2025-2705
- https://cn-sec.com/archives/tag/%E6%9C%97%E9%80%9FERP
