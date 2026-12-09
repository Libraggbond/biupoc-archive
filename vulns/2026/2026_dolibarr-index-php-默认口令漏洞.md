---
title: Dolibarr /index.php 默认口令漏洞
cve: ''
severity: 高危
type: 默认口令
vendor: dolibarr
product: Dolibarr
published: '2026-04-10'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/hi9-A0yOuO6WJNXTSuap0wtElI3TcoOpruvjQnxgzMuSAi63_0BGVmhauQaEKKZmjJ28O1QzaKTTSLVTfTjKpiU
references:
- https://wiki.dolibarr.org/index.php/Security_information
- https://forum.cloudron.io/topic/10637/dolibarr-default-username-and-password-not-working
- https://nextgestion.com/en/blog/the-5-best-practices-to-secure-your-dolibarr-
- https://www.acunetix.com/vulnerabilities/web/dolibarr-weak-password-recovery-mechanism-for-forgotten-password-vulnerability-cve-2021-25957/
- https://wiki.dolibarr.org/index.php/%E5%AE%89%E5%85%A8%E4%BF%A1%E6%81%AF
---

# Dolibarr /index.php 默认口令漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/hi9-A0yOuO6WJNXTSuap0wtElI3TcoOpruvjQnxgzMuSAi63_0BGVmhauQaEKKZmjJ28O1QzaKTTSLVTfTjKpiU) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：默认口令
- **影响产品**：Dolibarr
- **收录日期**：2026-04-10
- **PoC 状态**：Not yet public

## 描述

Dolibarr ERP/CRM 系统在安装后，其 /index.php?mainmenu=home 登录接口存在 ** 默认管理员账号密码（admin/admin 或 admin/changeme）** 未修改的安全风险，攻击者可通过构造 POST 请求直接登录后台，获取系统管理权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://wiki.dolibarr.org/index.php/Security_information
- https://forum.cloudron.io/topic/10637/dolibarr-default-username-and-password-not-working
- https://nextgestion.com/en/blog/the-5-best-practices-to-secure-your-dolibarr-
- https://www.acunetix.com/vulnerabilities/web/dolibarr-weak-password-recovery-mechanism-for-forgotten-password-vulnerability-cve-2021-25957/
- https://wiki.dolibarr.org/index.php/%E5%AE%89%E5%85%A8%E4%BF%A1%E6%81%AF
