---
title: PivotX 任意文件上传漏洞
cve: ''
severity: 中危
type: 其他
vendor: ''
product: PivotX
published: '2014-04-15'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/zAsOqL8bKOf9r6AVyaXOgCNMWTVe4ILYfLpJeLsV8oz8ZgyCk9Vl9LPe9cPBtTxueNJB5LwzakrK2w
references:
- https://nvd.nist.gov/vuln/detail/CVE-2014-0342
- https://www.kb.cert.org/vuls/id/901156
- https://avd.aliyun.com/product?prod=pivotx
- https://www.tenable.com/plugins/nessus/84703
- https://success.qualys.com/support/s/article/000002991
- https://nvd.nist.gov/vuln/detail/CVE-2017-7570
- https://vulners.com/seebug/SSV:62196
- https://nvd.nist.gov/vuln/detail/CVE-2017-14958
- https://www.clouddefense.ai/cve/2017/CVE-2017-8402
- https://radar.offseq.com/threat/pivotx-300-rc3-remote-code-execution-rce-9a112f96
---

# PivotX 任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/zAsOqL8bKOf9r6AVyaXOgCNMWTVe4ILYfLpJeLsV8oz8ZgyCk9Vl9LPe9cPBtTxueNJB5LwzakrK2w) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：其他
- **影响产品**：PivotX
- **收录日期**：2014-04-15
- **PoC 状态**：Not yet public

## 描述

Pivotx是一套开源的博客内容管理系统（Blog CMS）。该系统支持内置评论审查、垃圾信息防护和模板更换等功能。 PivotX 2.3.8及之前版本的fileupload.php脚本存在任意文件上传漏洞。远程攻击者可通过上传‘.php’或‘.php#’扩展名的文件利用该漏洞执行任意PHP代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/CVE-2014-0342
- https://www.kb.cert.org/vuls/id/901156
- https://avd.aliyun.com/product?prod=pivotx
- https://www.tenable.com/plugins/nessus/84703
- https://success.qualys.com/support/s/article/000002991
- https://nvd.nist.gov/vuln/detail/CVE-2017-7570
- https://vulners.com/seebug/SSV:62196
- https://nvd.nist.gov/vuln/detail/CVE-2017-14958
- https://www.clouddefense.ai/cve/2017/CVE-2017-8402
- https://radar.offseq.com/threat/pivotx-300-rc3-remote-code-execution-rce-9a112f96
