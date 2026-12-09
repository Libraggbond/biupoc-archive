---
title: D-Link NAS nas_sharing.cgi 命令注入漏洞
cve: ''
severity: 高危
type: Injection
vendor: d-link
product: D-Link
published: '2024-07-18'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/PW6s5qBquz1Zc6Sw_-UN1H_jAgplu5r2QUEhIV3JIfcaBYrcahEZA4UuE-n2Y7XwZZrvm0aXey-bfobHTvLz7a4192UQh5Cz
references:
- https://isms.csu.edu.tw/p/406-1147-14082,r22.php?Lang=zh-tw
- https://www.sentinelone.com/vulnerability-database/cve-2024-3273/
- https://nic.seu.edu.cn/info/1047/1255.htm
- https://nvd.nist.gov/vuln/detail/cve-2024-3273
- https://blog.csdn.net/qq_69775412/article/details/138335979
- https://my.saintcorporation.com/cgi-bin/exploit_info/dlink_nas_sharing
- https://www.techbang.com/posts/114354-affecting-92000-units-a-number-of-d-link-nas-devices-that
- https://www.crowdsec.net/blog/exploit-attacks-dlink-nas-cve-2024-3273
- https://github.com/passwa11/CVE-2024-3273
- https://www.greynoise.io/blog/cve-2024-3273-d-link-nas-rce-exploited-in-the-wild
- https://github.com/netsecfish/dlink
- https://socradar.io/free-tools/cve-radar/CVE-2024-3273
- https://isc.sans.edu/diary/31102
- https://community.fortinet.com/fortindrcloud-59/fortiguard-outbreak-alert-d-link-multiple-devices-attack-176713
- https://www.cyfirma.com/research/threat-actors-actively-exploiting-cve-2024-3273-underground-forums-share-ip-addresses-of-vulnerable-d-link-nas-devices/
- https://sternumiot.com/iot-blog/d-link-multiple-nas-device-command-injection-and-sternum-protection/
- https://supportannouncement.us.dlink.com/security/publication.aspx?name=SAP10383
- https://vuldb.com/vuln/259284
---

# D-Link NAS nas_sharing.cgi 命令注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/PW6s5qBquz1Zc6Sw_-UN1H_jAgplu5r2QUEhIV3JIfcaBYrcahEZA4UuE-n2Y7XwZZrvm0aXey-bfobHTvLz7a4192UQh5Cz) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：Injection
- **影响产品**：D-Link
- **收录日期**：2024-07-18
- **PoC 状态**：Not yet public

## 描述

D-Link DNS-320L, DNS-325, DNS-327L 与 DNS-340L中存在命令注入漏洞，此漏洞是由于未充分验证用户输入system的数据所导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://isms.csu.edu.tw/p/406-1147-14082,r22.php?Lang=zh-tw
- https://www.sentinelone.com/vulnerability-database/cve-2024-3273/
- https://nic.seu.edu.cn/info/1047/1255.htm
- https://nvd.nist.gov/vuln/detail/cve-2024-3273
- https://blog.csdn.net/qq_69775412/article/details/138335979
- https://my.saintcorporation.com/cgi-bin/exploit_info/dlink_nas_sharing
- https://www.techbang.com/posts/114354-affecting-92000-units-a-number-of-d-link-nas-devices-that
- https://www.crowdsec.net/blog/exploit-attacks-dlink-nas-cve-2024-3273
- https://github.com/passwa11/CVE-2024-3273
- https://www.greynoise.io/blog/cve-2024-3273-d-link-nas-rce-exploited-in-the-wild
- https://github.com/netsecfish/dlink
- https://socradar.io/free-tools/cve-radar/CVE-2024-3273
- https://isc.sans.edu/diary/31102
- https://community.fortinet.com/fortindrcloud-59/fortiguard-outbreak-alert-d-link-multiple-devices-attack-176713
- https://www.cyfirma.com/research/threat-actors-actively-exploiting-cve-2024-3273-underground-forums-share-ip-addresses-of-vulnerable-d-link-nas-devices/
- https://sternumiot.com/iot-blog/d-link-multiple-nas-device-command-injection-and-sternum-protection/
- https://supportannouncement.us.dlink.com/security/publication.aspx?name=SAP10383
- https://vuldb.com/vuln/259284
