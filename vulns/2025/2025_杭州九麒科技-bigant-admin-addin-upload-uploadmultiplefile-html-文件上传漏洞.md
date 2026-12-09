---
title: 杭州九麒科技 BigAnt-Admin /Addin/Upload/uploadMultipleFile.html 文件上传漏洞
cve: ''
severity: 高危
type: 文件上传,HW-2025
vendor: ''
product: 杭州九麒科技BigAnt Admin
published: '2025-07-22'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/ukBaRIpREZGpHQA4c_bMo9TCWHfBYHBM77DqNN2f3-1_qRdvTxRAlXS_mo5oUytdXMhOyd3xS4z6uWLgd2c5My0RU0Ufg3aV0sItLysdsaYOTD1st1C--mTaPSIvDMTJES6NfcCFomXrNMvTTwCibQ
references:
- https://www.ddpoc.com/DVB-2025-9001.html
- https://cn-sec.com/archives/3922830.html
- https://cn-sec.com/archives/4095059.html
- https://nosec.org/m/share/5902.html
- https://www.gm7.org/archives/32778
- https://vulncheck.com/blog/bigant-cve-2025-0364
---

# 杭州九麒科技 BigAnt-Admin /Addin/Upload/uploadMultipleFile.html 文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ukBaRIpREZGpHQA4c_bMo9TCWHfBYHBM77DqNN2f3-1_qRdvTxRAlXS_mo5oUytdXMhOyd3xS4z6uWLgd2c5My0RU0Ufg3aV0sItLysdsaYOTD1st1C--mTaPSIvDMTJES6NfcCFomXrNMvTTwCibQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：文件上传,HW-2025
- **影响产品**：杭州九麒科技BigAnt Admin
- **收录日期**：2025-07-22
- **PoC 状态**：Not yet public

## 描述

杭州九麒科技 BigAnt-Admin 是一款企业级管理系统，提供多种功能支持。该系统的 /Addin/Upload/uploadMultipleFile.html 接口存在文件上传漏洞，攻击者可以通过上传特制的 PHP 文件，执行恶意代码，实现服务器的远程控制，可能导致敏感信息泄露、数据篡改等危害。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2025-9001.html
- https://cn-sec.com/archives/3922830.html
- https://cn-sec.com/archives/4095059.html
- https://nosec.org/m/share/5902.html
- https://www.gm7.org/archives/32778
- https://vulncheck.com/blog/bigant-cve-2025-0364
