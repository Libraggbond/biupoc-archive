---
title: vBulletin 注入漏洞
cve: ''
severity: 严重
type: 其他
vendor: vbulletin
product: vBulletin
published: '2020-08-12'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/uzqMkJCn0k3I1AzEb2saOs83-skukhfctHNLH0R2E8quMiKiEhbKZqnzyURPhrM
references:
- https://avd.aliyun.com/product?prod=vbulletin
- https://blog.nsfocus.net/tag/vbulletin%E6%BC%8F%E6%B4%9E/
- https://wlzx.cug.edu.cn/info/1072/1984.htm
- https://stack.chaitin.com/vuldb/detail/3fc9a7bd-54ea-4a94-805d-05d9cae4b35c
- https://forum.90sec.com/t/topic/1024
- https://nosec.org/m/share/3022.html
- https://qkl.seebug.org/vuldb/ssvid-92354
- https://www.ithome.com.tw/news/169300
- https://www.dptech.com/index.php?m=content&c=index&a=show&catid=75&id=1312
- https://bbs.kanxue.com/thread-196449.htm
- https://www.cnblogs.com/AtesetEnginner/p/11662507.html
- https://www.sentinelone.com/blog/vbulletin-cve-2023-25135/
- https://github.com/Sachinart/vbulletin-rce
- https://www.wangsu.com/news/content/blog/3617
- https://www.invicti.com/web-application-vulnerabilities/vbulletin-php-object-injection-vulnerability
- https://www.juniper.net/us/en/threatlabs/ips-signatures/detail.HTTP:PHP:VBULLETIN-PHP-OBJ-INJ.html
- https://app.opencve.io/cve/?vendor=vbulletin&product=vbulletin&page=1
- https://github.com/rezasp/vbscan/blob/master/exploit/vbscandb.txt
- https://pentest-tools.com/vulnerabilities-exploits/vbulletin-423-sql-injection_3420
- https://www.acunetix.com/vulnerabilities/web/vbulletin-4-up-to-4-1-2-search-php-sql-injection/
- https://blog.sucuri.net/2014/07/sql-injection-on-vbulletin-5-x.html
- https://www.networkworld.com/article/681082/byod-hackers-exploit-vbulletin-vulnerability-to-inject-rogue-administrator-accounts.html
- https://www.exploit-db.com/exploits/32017
- https://nvd.nist.gov/vuln/detail/CVE-2016-6195
- https://karmainsecurity.com/KIS-2019-01
- https://www.invicti.com/web-application-vulnerabilities/vbulletin-5-6-1-nodeid-sql-injection
- https://www.vbulletin.com/forum/project.php?issueid=21615
- https://www.cnvd.org.cn/flaw/show/CNVD-2013-00028
---

# vBulletin 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/uzqMkJCn0k3I1AzEb2saOs83-skukhfctHNLH0R2E8quMiKiEhbKZqnzyURPhrM) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：其他
- **影响产品**：vBulletin
- **收录日期**：2020-08-12
- **PoC 状态**：Not yet public

## 描述

vBulletin是美国InternetBrands和vBulletinSolutions公司的一款基于PHP和MySQL的开源Web论坛程序。 vBulletin 5.5.4版本至5.6.2版本中存在安全漏洞。攻击者可借助带有特制subWidgets数据的ajax/render/widget_tabbedcontainer_tab_panel请求利用该漏洞执行命令。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://avd.aliyun.com/product?prod=vbulletin
- https://blog.nsfocus.net/tag/vbulletin%E6%BC%8F%E6%B4%9E/
- https://wlzx.cug.edu.cn/info/1072/1984.htm
- https://stack.chaitin.com/vuldb/detail/3fc9a7bd-54ea-4a94-805d-05d9cae4b35c
- https://forum.90sec.com/t/topic/1024
- https://nosec.org/m/share/3022.html
- https://qkl.seebug.org/vuldb/ssvid-92354
- https://www.ithome.com.tw/news/169300
- https://www.dptech.com/index.php?m=content&c=index&a=show&catid=75&id=1312
- https://bbs.kanxue.com/thread-196449.htm
- https://www.cnblogs.com/AtesetEnginner/p/11662507.html
- https://www.sentinelone.com/blog/vbulletin-cve-2023-25135/
- https://github.com/Sachinart/vbulletin-rce
- https://www.wangsu.com/news/content/blog/3617
- https://www.invicti.com/web-application-vulnerabilities/vbulletin-php-object-injection-vulnerability
- https://www.juniper.net/us/en/threatlabs/ips-signatures/detail.HTTP:PHP:VBULLETIN-PHP-OBJ-INJ.html
- https://app.opencve.io/cve/?vendor=vbulletin&product=vbulletin&page=1
- https://github.com/rezasp/vbscan/blob/master/exploit/vbscandb.txt
- https://pentest-tools.com/vulnerabilities-exploits/vbulletin-423-sql-injection_3420
- https://www.acunetix.com/vulnerabilities/web/vbulletin-4-up-to-4-1-2-search-php-sql-injection/
- https://blog.sucuri.net/2014/07/sql-injection-on-vbulletin-5-x.html
- https://www.networkworld.com/article/681082/byod-hackers-exploit-vbulletin-vulnerability-to-inject-rogue-administrator-accounts.html
- https://www.exploit-db.com/exploits/32017
- https://nvd.nist.gov/vuln/detail/CVE-2016-6195
- https://karmainsecurity.com/KIS-2019-01
- https://www.invicti.com/web-application-vulnerabilities/vbulletin-5-6-1-nodeid-sql-injection
- https://www.vbulletin.com/forum/project.php?issueid=21615
- https://www.cnvd.org.cn/flaw/show/CNVD-2013-00028
