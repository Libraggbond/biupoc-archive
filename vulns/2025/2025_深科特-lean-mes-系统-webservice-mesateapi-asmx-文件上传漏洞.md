---
title: 深科特 LEAN MES 系统 WebService/MesATEApi.asmx 文件上传漏洞
cve: ''
severity: 严重
type: 文件上传
vendor: 深科特
product: 深科特LEAN MES系统
published: '2025-12-12'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/_7n7LTalIcqsSd5_F2U9ln8vn9xSmgLWQ4CQRVFirgZwPHzSBOdOJJh-qwsBrIpCTIYVLXL3Bg8YlTxlWzBIeOoFBJa36-iOA9msUCj_eDYfPF6YfdJ42d50c2qx5snKFg
references:
- https://cn-sec.com/archives/5045917.html
- https://www.gm7.org/archives/45868
- https://www.ddpoc.com/DVB-2026-10608.html
- https://zone.ci/secarticles/wx/502138.html
- http://wiki.tidesec.com/log
- https://cn-sec.com/archives/tag/%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0/page/2
---

# 深科特 LEAN MES 系统 WebService/MesATEApi.asmx 文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/_7n7LTalIcqsSd5_F2U9ln8vn9xSmgLWQ4CQRVFirgZwPHzSBOdOJJh-qwsBrIpCTIYVLXL3Bg8YlTxlWzBIeOoFBJa36-iOA9msUCj_eDYfPF6YfdJ42d50c2qx5snKFg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件上传
- **影响产品**：深科特LEAN MES系统
- **收录日期**：2025-12-12
- **PoC 状态**：Not yet public

## 描述

深科特LEAN MES系统是一款用于制造执行系统的管理软件，旨在优化生产流程并提高效率。该系统的 WebService/MesATEApi.asmx 接口存在文件上传漏洞，攻击者可以通过上传特制的aspx文件，执行恶意代码，从而获取服务器权限，导致系统安全受到严重威胁。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cn-sec.com/archives/5045917.html
- https://www.gm7.org/archives/45868
- https://www.ddpoc.com/DVB-2026-10608.html
- https://zone.ci/secarticles/wx/502138.html
- http://wiki.tidesec.com/log
- https://cn-sec.com/archives/tag/%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0/page/2
