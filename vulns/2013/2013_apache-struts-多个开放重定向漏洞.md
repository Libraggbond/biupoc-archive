---
title: Apache Struts 多个开放重定向漏洞
cve: ''
severity: 中危
type: 未授权访问
vendor: apache
product: Apache Struts
published: '2013-07-20'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/AkmxxMWliZKQea6r8Pnm2sJ-AYPs7Ywc--D-8H2h3SQ1prAssT8GGlPKBQTtOhEl-Jv8v9cifDAAWaly549sm-FcifU
references:
- https://nvd.nist.gov/vuln/detail/CVE-2013-2248
- https://www.bt.cn/bbs/thread-9041-1-1.html
- https://www.cnblogs.com/crayonxiaoxin/p/17036087.html
- https://www.yisu.com/cve/53493.html
- http://struts.apache.org/release/2.3.x/docs/s2-017.html
- https://github.com/advisories/GHSA-rpj9-r897-wc6q
- https://www.exploit-db.com/exploits/38666
- https://avd.aliyun.com/detail?id=AVD-2013-2248
- https://www.tenable.com/plugins/nessus/117362
- https://cwiki.apache.org/confluence/display/WW/S2-017
---

# Apache Struts 多个开放重定向漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/AkmxxMWliZKQea6r8Pnm2sJ-AYPs7Ywc--D-8H2h3SQ1prAssT8GGlPKBQTtOhEl-Jv8v9cifDAAWaly549sm-FcifU) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：未授权访问
- **影响产品**：Apache Struts
- **收录日期**：2013-07-20
- **PoC 状态**：Not yet public

## 描述

Apache Struts是美国阿帕奇（Apache）软件基金会负责维护的一个开源项目，是一套用于创建企业级Java Web应用的开源MVC框架，主要提供两个版本框架产品，Struts 1和Struts 2。 Apache Struts 2.0.0至2.3.15版本中存在多个开放重定向漏洞，该漏洞源于程序没有正确过滤用户提交的输入。攻击者可利用这些漏洞构造特制的URI诱使用户跟随，用户打开连接将被重定向到攻击者控制的网站，有助于钓鱼攻击，也可能存在其他形式的攻击。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/CVE-2013-2248
- https://www.bt.cn/bbs/thread-9041-1-1.html
- https://www.cnblogs.com/crayonxiaoxin/p/17036087.html
- https://www.yisu.com/cve/53493.html
- http://struts.apache.org/release/2.3.x/docs/s2-017.html
- https://github.com/advisories/GHSA-rpj9-r897-wc6q
- https://www.exploit-db.com/exploits/38666
- https://avd.aliyun.com/detail?id=AVD-2013-2248
- https://www.tenable.com/plugins/nessus/117362
- https://cwiki.apache.org/confluence/display/WW/S2-017
