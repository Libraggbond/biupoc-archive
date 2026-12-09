---
title: 扁鹊医疗 /AppService/BQMedical/WebServiceForFirstaidApp.asmx/GetMonitorList SQL 注入漏洞
cve: ''
severity: 高危
type: SQL注入,AI,HW-2025
vendor: ''
product: 扁鹊医疗
published: '2025-07-07'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/tcux6fJlUFyjcxIFfKhGuEfDGlgdmLtFUKZvxMwB6_-cKqmkzRMSWZyQ5Rkx2As4mZ-mkLJ7WsZWtfiv4iDfPCPb6YOeiMbDNV9GMXPIX-gxzY_V8ouJOAFsWQHGbWrn-aA9xdjvj1YTF2sWGPw-5NqR92Q
references:
- https://github.com/kk12-30/2025hvv
- https://nosec.org/m/share/5890.html
- https://cn-sec.com/archives/4229983.html
- https://www.gm7.org/archives/4453
- https://cn-sec.com/archives/4230118.html
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://adg.csdn.net/694cfdbb5b9f5f31781ac04d.html
---

# 扁鹊医疗 /AppService/BQMedical/WebServiceForFirstaidApp.asmx/GetMonitorList SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/tcux6fJlUFyjcxIFfKhGuEfDGlgdmLtFUKZvxMwB6_-cKqmkzRMSWZyQ5Rkx2As4mZ-mkLJ7WsZWtfiv4iDfPCPb6YOeiMbDNV9GMXPIX-gxzY_V8ouJOAFsWQHGbWrn-aA9xdjvj1YTF2sWGPw-5NqR92Q) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入,AI,HW-2025
- **影响产品**：扁鹊医疗
- **收录日期**：2025-07-07
- **PoC 状态**：Not yet public

## 描述

扁鹊飞救智能急救与质控系统是飞救医疗科技（北京）有限公司研发的，集生命体征数据实时采集与远程传输、院前急救电子病历、现场监控、远程诊断程序。该漏洞存在于扁鹊医疗系统的接口 /AppService/BQMedical/WebServiceForFirstaidApp.asmx/GetMonitorList 中，攻击者可以通过构造恶意的SQL语句，利用该漏洞获取数据库中的敏感信息，可能导致数据泄露和系统被入侵。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/kk12-30/2025hvv
- https://nosec.org/m/share/5890.html
- https://cn-sec.com/archives/4229983.html
- https://www.gm7.org/archives/4453
- https://cn-sec.com/archives/4230118.html
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://adg.csdn.net/694cfdbb5b9f5f31781ac04d.html
