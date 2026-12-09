---
title: vBulletin 5.x widgetConfig 远程代码执行漏洞
cve: ''
severity: 严重
type: 其他
vendor: vbulletin
product: vBulletin
published: '2019-09-25'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/crSafWAWUxMjRiZDAvqs6hFGMuAA4ZyQLec37CJllgRXqVBxLGEcxJK-B6B8PTfkwIae5C0pkro8DYys3m6737IkUo8wKRDnUKLwSp3i
references:
- https://github.com/jas502n/CVE-2019-16759
- https://www.cve.org/CVERecord?id=CVE-2019-16759
- https://www.rapid7.com/db/modules/exploit/multi/http/vbulletin_widgetconfig_rce/
- https://avd.aliyun.com/detail?id=AVD-2019-16759
- https://unit42.paloaltonetworks.com/cve-2020-17496/
- https://nvd.nist.gov/vuln/detail/cve-2019-16759
- https://stack.chaitin.com/vuldb/detail/a41dbdac-678e-40bb-ab45-0e608713cf21
- https://gryffinbit.top/2022/11/15/vBulletin-5-x-RCE%EF%BC%88CVE-2019-16759%EF%BC%89%E5%A4%8D%E7%8E%B0%E5%8F%8A%E6%B5%81%E9%87%8F%E5%88%86%E6%9E%90/
- https://blog.nsfocus.net/vbulletin-5-rce-vulnerability/
- https://wiki.96.mk/Web%E5%AE%89%E5%85%A8/vBulletin/%EF%BC%88CVE-2019-16759%EF%BC%89vBulletin%205.x%20%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E/
- https://www.exploit-db.com/exploits/47437
- https://www.4hou.com/posts/o7kj
- https://cloud.tencent.com/developer/article/1554919
- https://www.exploit-db.com/exploits/47447
- https://www.secpod.com/blog/vbulletin-remote-code-execution-vulnerability-cve-2019-16759
- https://medium.com/@sucuri_security/zero-day-rce-in-vbulletin-v5-0-0-v5-5-4-d2e548b7d45a
- https://threatprotect.qualys.com/2019/10/10/vbulletin-remote-code-execution-vulnerability/
- https://www.sonicwall.com/blog/cve-2020-17496-vbulletin-rce-vulnerability-actively-being-exploited-in-the-wild
- https://thehackernews.com/2020/08/vBulletin-vulnerability-exploit.html
- https://beaglesecurity.com/blog/vulnerability/oday-rce-in-vbulletin-fix-bypass.html
---

# vBulletin 5.x widgetConfig 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/crSafWAWUxMjRiZDAvqs6hFGMuAA4ZyQLec37CJllgRXqVBxLGEcxJK-B6B8PTfkwIae5C0pkro8DYys3m6737IkUo8wKRDnUKLwSp3i) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：其他
- **影响产品**：vBulletin
- **收录日期**：2019-09-25
- **PoC 状态**：Not yet public

## 描述

vBulletin 是美国 InternetBrands 和 vBulletinSolutions 公司的一款基于 PHP 和 MySQL 的开源 Web 论坛程序。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/jas502n/CVE-2019-16759
- https://www.cve.org/CVERecord?id=CVE-2019-16759
- https://www.rapid7.com/db/modules/exploit/multi/http/vbulletin_widgetconfig_rce/
- https://avd.aliyun.com/detail?id=AVD-2019-16759
- https://unit42.paloaltonetworks.com/cve-2020-17496/
- https://nvd.nist.gov/vuln/detail/cve-2019-16759
- https://stack.chaitin.com/vuldb/detail/a41dbdac-678e-40bb-ab45-0e608713cf21
- https://gryffinbit.top/2022/11/15/vBulletin-5-x-RCE%EF%BC%88CVE-2019-16759%EF%BC%89%E5%A4%8D%E7%8E%B0%E5%8F%8A%E6%B5%81%E9%87%8F%E5%88%86%E6%9E%90/
- https://blog.nsfocus.net/vbulletin-5-rce-vulnerability/
- https://wiki.96.mk/Web%E5%AE%89%E5%85%A8/vBulletin/%EF%BC%88CVE-2019-16759%EF%BC%89vBulletin%205.x%20%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E/
- https://www.exploit-db.com/exploits/47437
- https://www.4hou.com/posts/o7kj
- https://cloud.tencent.com/developer/article/1554919
- https://www.exploit-db.com/exploits/47447
- https://www.secpod.com/blog/vbulletin-remote-code-execution-vulnerability-cve-2019-16759
- https://medium.com/@sucuri_security/zero-day-rce-in-vbulletin-v5-0-0-v5-5-4-d2e548b7d45a
- https://threatprotect.qualys.com/2019/10/10/vbulletin-remote-code-execution-vulnerability/
- https://www.sonicwall.com/blog/cve-2020-17496-vbulletin-rce-vulnerability-actively-being-exploited-in-the-wild
- https://thehackernews.com/2020/08/vBulletin-vulnerability-exploit.html
- https://beaglesecurity.com/blog/vulnerability/oday-rce-in-vbulletin-fix-bypass.html
