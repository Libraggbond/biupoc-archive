---
title: 用友 NC /nc.itf.bap.service.IBapIOService 文件读取漏洞
cve: ''
severity: 中危
type: 文件读取
vendor: 用友
product: 用友NC
published: '2024-11-21'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/JfUUOlU7N1oeT35qnDgnAsCnEmMdJvnGrAxCg2Flr1N-a9j6YydcWDlp7eVXCX3xw_q1ymMrs1kZmv-d0jxUau1xdFYTtgtAxlvxSi_DdVGAbd9z
references:
- https://mrxn.net/jswz/yonyou-ncc-uapws-service-IBapIOService-getBapTable-sqli.html
- https://mrxn.net/jswz/yonyou-ncc-uapws-service-IBapIOService-getBapTableDatas-sqli.html
- https://github.com/for-A1kaid/CodeAudit/blob/main/Code_Audit/nccloud.md
- https://nosec.org/m/share/5890.html
- https://cn-sec.com/archives/4221978.html
- https://github.com/adysec/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BNC%E7%9A%84download%E6%96%87%E4%BB%B6%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://zone.huoxian.cn/d/194-nc
---

# 用友 NC /nc.itf.bap.service.IBapIOService 文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/JfUUOlU7N1oeT35qnDgnAsCnEmMdJvnGrAxCg2Flr1N-a9j6YydcWDlp7eVXCX3xw_q1ymMrs1kZmv-d0jxUau1xdFYTtgtAxlvxSi_DdVGAbd9z) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：文件读取
- **影响产品**：用友NC
- **收录日期**：2024-11-21
- **PoC 状态**：Not yet public

## 描述

用友 NC 是用友网络科技股份有限公司开发的一款大型企业数字化平台。&nbsp;用友 NC /nc.itf.bap.service.IBapIOService 接口存在XML实体注入漏洞，未经身份验证攻击者可通过该漏洞读取系统重要文件（如数据库配置文件、系统配置文件）、数据库配置文件等等，导致网站处于极度不安全状态。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/yonyou-ncc-uapws-service-IBapIOService-getBapTable-sqli.html
- https://mrxn.net/jswz/yonyou-ncc-uapws-service-IBapIOService-getBapTableDatas-sqli.html
- https://github.com/for-A1kaid/CodeAudit/blob/main/Code_Audit/nccloud.md
- https://nosec.org/m/share/5890.html
- https://cn-sec.com/archives/4221978.html
- https://github.com/adysec/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BNC%E7%9A%84download%E6%96%87%E4%BB%B6%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://zone.huoxian.cn/d/194-nc
