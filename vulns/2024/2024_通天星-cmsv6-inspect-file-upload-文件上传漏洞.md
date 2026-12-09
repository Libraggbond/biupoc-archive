---
title: 通天星 CMSV6 /inspect_file/upload 文件上传漏洞
cve: ''
severity: 严重
type: 文件上传
vendor: ''
product: 通天星CMSV6
published: '2024-04-03'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/z27Y2MqcsgcrViyPsjXnK6Sdo4_z7HZMXWbCr0fPwcaBTbafETEiVg3MqHGFCPZdEWfAy8UT5TD99HgKixzz02e3tF18Qcnw6tMNFYnsbDwRvg
references:
- https://gobysec.net/updates#TongTianXing
---

# 通天星 CMSV6 /inspect_file/upload 文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/z27Y2MqcsgcrViyPsjXnK6Sdo4_z7HZMXWbCr0fPwcaBTbafETEiVg3MqHGFCPZdEWfAy8UT5TD99HgKixzz02e3tF18Qcnw6tMNFYnsbDwRvg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件上传
- **影响产品**：通天星CMSV6
- **收录日期**：2024-04-03
- **PoC 状态**：Not yet public

## 描述

通天星CMSV6车载视频监控平台是东莞市通天星软件科技有限公司研发的监控平台，通天星CMSV6产品覆盖车载录像机、单兵录像机、网络监控摄像机、行驶记录仪等产品的视频综合平台。通天星CMS系统 upload 接口存在任意文件上传漏洞，该漏洞使得攻击者可以在受影响的系统上上传恶意文件，潜在风险包括远程执行恶意代码、访问敏感数据，以及其他危险操作。攻击者可以通过上传恶意文件来滥用系统。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://gobysec.net/updates#TongTianXing
