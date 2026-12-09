---
title: ImpressPages CMS未明远程代码执行漏洞
cve: ''
severity: 高危
type: 远程代码执行
vendor: ''
product: ImpressPages CMS
published: '2012-10-07'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/4zSiTkFnDVx558QzX3sU1IaBkMJ4bUEMAMgHKPvBL3WfjZ4FGdfL6v5L8eMe38FwwHU9CBEvf8jtZoRer5rT1ODfcwC5jjHXQQ
references:
- https://www.exploit-db.com/exploits/29331
- https://www.nccgroup.com/research/remote-code-execution-in-impresspages-cms/
- http://vulert.com/vuln-db/CVE-2011-4943
- https://pentest-tools.com/vulnerabilities-exploits/impresspages-cms-actionsphp-remote-code-execution-vulnerability_8717
- https://seclists.org/oss-sec/2012/q1/731
- https://www.zeroscience.mk/advisories/ZSL-2013-5159.html
- https://www.nccgroup.com/research/impress-pages-cms-remote-code-execution/
- https://github.com/advisories/GHSA-4xf9-4r44-86rc
- https://access.redhat.com/security/cve/cve-2011-4943
- https://www.tenable.com/plugins/nessus/64686
---

# ImpressPages CMS未明远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/4zSiTkFnDVx558QzX3sU1IaBkMJ4bUEMAMgHKPvBL3WfjZ4FGdfL6v5L8eMe38FwwHU9CBEvf8jtZoRer5rT1ODfcwC5jjHXQQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：远程代码执行
- **影响产品**：ImpressPages CMS
- **收录日期**：2012-10-07
- **PoC 状态**：Not yet public

## 描述

ImpressPages CMS 1.0.12版本和其他的1.0.13之前版本中的ip_cms/modules/standard/content_management/actions.php中存在Eval注入漏洞。远程攻击者可利用该漏洞通过cm_group参数，执行任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.exploit-db.com/exploits/29331
- https://www.nccgroup.com/research/remote-code-execution-in-impresspages-cms/
- http://vulert.com/vuln-db/CVE-2011-4943
- https://pentest-tools.com/vulnerabilities-exploits/impresspages-cms-actionsphp-remote-code-execution-vulnerability_8717
- https://seclists.org/oss-sec/2012/q1/731
- https://www.zeroscience.mk/advisories/ZSL-2013-5159.html
- https://www.nccgroup.com/research/impress-pages-cms-remote-code-execution/
- https://github.com/advisories/GHSA-4xf9-4r44-86rc
- https://access.redhat.com/security/cve/cve-2011-4943
- https://www.tenable.com/plugins/nessus/64686
