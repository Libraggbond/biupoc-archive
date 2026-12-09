---
title: LTE Wireless Router /login.cgi 默认口令漏洞
cve: ''
severity: 高危
type: 默认口令
vendor: ''
product: LTE Wireless Router
published: '2025-05-09'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/M69FR2CaCsNv4HuKcbMMHwctYR12p2KsP4JXS-u1bQP-Jjm-uNikKe4RrmMqW8Tgni-l80Csg91Je4AvV2IF-btVOd_euVx17tA5Mg
references:
- https://www.ddpoc.com/DVB-2025-9371.html
- https://pierrekim.github.io/blog/2016-04-04-quanta-lte-routers-vulnerabilities.html
- https://www.zyxel.com/global/en/support/security-advisories/zyxel-security-advisory-for-cgi-vulnerability-of-lte
- https://sec-consult.com/vulnerability-lab/advisory/multiple-critical-vulnerabilities-in-t-mobile-home-net-router-lte/
- https://www.sentinelone.com/vulnerability-database/cve-2017-20222/
- https://cyberonesecurity.com/offensive-security/critical-vulnerabilities-discovered-in-mofi-routers/
- https://wwws.nightwatchcybersecurity.com/2017/05/09/multiple-vulnerabilities-in-asus-routers/
---

# LTE Wireless Router /login.cgi 默认口令漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/M69FR2CaCsNv4HuKcbMMHwctYR12p2KsP4JXS-u1bQP-Jjm-uNikKe4RrmMqW8Tgni-l80Csg91Je4AvV2IF-btVOd_euVx17tA5Mg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：默认口令
- **影响产品**：LTE Wireless Router
- **收录日期**：2025-05-09
- **PoC 状态**：Not yet public

## 描述

LTE Wireless Router相关设备的后台管理平台/login.cgi接口存在默认口令，无需复杂验证就能直接登录。攻击者可登录后获取用户敏感信息，并对设备管理下的用户进行网络管理。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2025-9371.html
- https://pierrekim.github.io/blog/2016-04-04-quanta-lte-routers-vulnerabilities.html
- https://www.zyxel.com/global/en/support/security-advisories/zyxel-security-advisory-for-cgi-vulnerability-of-lte
- https://sec-consult.com/vulnerability-lab/advisory/multiple-critical-vulnerabilities-in-t-mobile-home-net-router-lte/
- https://www.sentinelone.com/vulnerability-database/cve-2017-20222/
- https://cyberonesecurity.com/offensive-security/critical-vulnerabilities-discovered-in-mofi-routers/
- https://wwws.nightwatchcybersecurity.com/2017/05/09/multiple-vulnerabilities-in-asus-routers/
