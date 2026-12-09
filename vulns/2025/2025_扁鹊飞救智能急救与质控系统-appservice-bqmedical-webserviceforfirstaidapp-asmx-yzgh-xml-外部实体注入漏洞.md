---
title: 扁鹊飞救智能急救与质控系统 /AppService/BQMedical/WebServiceForFirstaidApp.asmx/YZGH XML 外部实体注入漏洞
cve: ''
severity: 严重
type: XML外部实体注入,HW-2025
vendor: ''
product: 扁鹊飞救智能急救与质控系统
published: '2025-07-09'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/96qOFCwb-dxK9NOhmxnpJ64SFse7SOm7DuGCUE_6G7d67Cob_CYni62EM_gEzM50EdwYCDbaVyu2G_5VXWIau3WKsQJs9tUTd07HIjzrGWM8DCjmUM3AXAxqW2UADTXK3bbKqcfPZV00uqCPuxhVkNnednUCEgs9acGGUvTln3gLjBE1Js6VHobZxZQtECE9OgnWTw
references:
- https://cn-sec.com/archives/4294684.html
- https://nosec.org/m/share/5892.html
- https://github.com/kk12-30/2025hvv
- https://cn-sec.com/archives/4160402.html
- https://nosec.org/m/share/5890.html
- https://www.tutusec.com/page/14
- https://zhuanlan.zhihu.com/p/1932214870562047555
---

# 扁鹊飞救智能急救与质控系统 /AppService/BQMedical/WebServiceForFirstaidApp.asmx/YZGH XML 外部实体注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/96qOFCwb-dxK9NOhmxnpJ64SFse7SOm7DuGCUE_6G7d67Cob_CYni62EM_gEzM50EdwYCDbaVyu2G_5VXWIau3WKsQJs9tUTd07HIjzrGWM8DCjmUM3AXAxqW2UADTXK3bbKqcfPZV00uqCPuxhVkNnednUCEgs9acGGUvTln3gLjBE1Js6VHobZxZQtECE9OgnWTw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：XML外部实体注入,HW-2025
- **影响产品**：扁鹊飞救智能急救与质控系统
- **收录日期**：2025-07-09
- **PoC 状态**：Not yet public

## 描述

扁鹊飞救智能急救与质控系统是一款专注于急救与医疗质控的智能化系统，旨在提升医疗服务效率和质量。该系统的 WebServiceForFirstaidApp.asmx 的 YZGH 接口存在 XML 实体注入漏洞，攻击者可以通过构造恶意的 XML 请求，利用文件读取的方式获取系统敏感文件内容，从而导致信息泄露和潜在的安全风险。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cn-sec.com/archives/4294684.html
- https://nosec.org/m/share/5892.html
- https://github.com/kk12-30/2025hvv
- https://cn-sec.com/archives/4160402.html
- https://nosec.org/m/share/5890.html
- https://www.tutusec.com/page/14
- https://zhuanlan.zhihu.com/p/1932214870562047555
