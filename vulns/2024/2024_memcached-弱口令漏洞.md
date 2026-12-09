---
title: Memcached 弱口令漏洞
cve: ''
severity: 严重
type: 弱口令
vendor: ''
product: Memcache
published: '2024-01-25'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/RqtkEoLHRxHRQQqPkneSIXsd00k55f78U86ySh62oykUN2VfI3pRIOhFE6FEvYiXp7Q
references:
- https://saucer-man.com/information-security/437.html
- https://avd.aliyun.com/product?prod=memcached
- https://zhuanlan.zhihu.com/p/660042219
- http://www.blkstone.me/2019/04/memcached-unauthorized-access/
- https://wiki.96.mk/Web%E5%AE%89%E5%85%A8/Memcache/Memcache%E6%9C%AA%E6%8E%88%E6%9D%83%E8%AE%BF%E9%97%AE/
- https://www.volcengine.com/docs/6507/148222
- https://github.com/Echocipher/Pentest-Wiki
- https://comate.baidu.com/zh/page/f8pj8s8i7e0
- https://www.tddx.net/post-434.html
- https://blog.csdn.net/grpc6streamer/article/details/154479444
- https://www.cnblogs.com/xiaozi/p/8276647.html
- https://www.bilibili.com/read/cv16802957/
- https://www.alibabacloud.com/zh/notice/memcached_03_03
- https://blog.nsfocus.net/memcache-unauthorized-access-exploit/
- https://cloud.tencent.com/developer/article/1141305
- https://www.akamai.com/zh/glossary/what-is-a-memcached-ddos-attack
- http://maidang.cool/2020/15891.html
- https://www.anquanke.com/post/id/84827
- https://juejin.cn/post/6950953340914106405
- https://app.opencve.io/cve/?vendor=memcached
- https://www.invicti.com/web-application-vulnerabilities/memcached-unauthorized-access-vulnerability
- https://blog.talosintelligence.com/memcached-patch-failure/
- https://www.couchbase.com/forums/t/couchbase-vulnerability-memcached-service-accessible-without-authentication/21299
- https://medium.com/@hacker_might/unleashing-memcached-the-double-edged-sword-of-speed-and-vulnerability-a103169a28d2
- https://access.redhat.com/security/cve/cve-2026-47784
- https://www.linkedin.com/posts/param-kalaria_cybersecurity-infosec-vulnerabilitymanagement-activity-7465284840020516865-pwAU
- https://blackkite.com/blog/focus-friday-tprm-insights-on-critical-vulnerabilities-in-langflow-freebsd-and-memcached
- https://gbhackers.com/memcached-sasl-flaw-enumeration-attacks/
- https://www.cvedetails.com/version/1215706/Memcached-Memcached-1.4.28.html
- https://hackviser.com/tactics/pentesting/services/memcached
- https://www.bleepingcomputer.com/news/security/proof-of-concept-code-for-memcached-ddos-attacks-published-online/
- https://www.exploit-db.com/exploits/40696
---

# Memcached 弱口令漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/RqtkEoLHRxHRQQqPkneSIXsd00k55f78U86ySh62oykUN2VfI3pRIOhFE6FEvYiXp7Q) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：弱口令
- **影响产品**：Memcache
- **收录日期**：2024-01-25
- **PoC 状态**：Not yet public

## 描述

Memcached是一个通用的分布式内存缓存系统。它通常用于加速动态数据库驱动的网站缓存数据和对象在 RAM 中，以减少外部数据源(如数据库或 API)必须读取的次数。(来自维基百科)虽然 Memcached 支持 SASL，但是大多数实例是在没有身份验证的情况下公开的。如果攻击者获得了一个凭据或者未授权访问，可以导致数据库数据泄露或被删除勒索，从而造成严重的数据安全事故。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://saucer-man.com/information-security/437.html
- https://avd.aliyun.com/product?prod=memcached
- https://zhuanlan.zhihu.com/p/660042219
- http://www.blkstone.me/2019/04/memcached-unauthorized-access/
- https://wiki.96.mk/Web%E5%AE%89%E5%85%A8/Memcache/Memcache%E6%9C%AA%E6%8E%88%E6%9D%83%E8%AE%BF%E9%97%AE/
- https://www.volcengine.com/docs/6507/148222
- https://github.com/Echocipher/Pentest-Wiki
- https://comate.baidu.com/zh/page/f8pj8s8i7e0
- https://www.tddx.net/post-434.html
- https://blog.csdn.net/grpc6streamer/article/details/154479444
- https://www.cnblogs.com/xiaozi/p/8276647.html
- https://www.bilibili.com/read/cv16802957/
- https://www.alibabacloud.com/zh/notice/memcached_03_03
- https://blog.nsfocus.net/memcache-unauthorized-access-exploit/
- https://cloud.tencent.com/developer/article/1141305
- https://www.akamai.com/zh/glossary/what-is-a-memcached-ddos-attack
- http://maidang.cool/2020/15891.html
- https://www.anquanke.com/post/id/84827
- https://juejin.cn/post/6950953340914106405
- https://app.opencve.io/cve/?vendor=memcached
- https://www.invicti.com/web-application-vulnerabilities/memcached-unauthorized-access-vulnerability
- https://blog.talosintelligence.com/memcached-patch-failure/
- https://www.couchbase.com/forums/t/couchbase-vulnerability-memcached-service-accessible-without-authentication/21299
- https://medium.com/@hacker_might/unleashing-memcached-the-double-edged-sword-of-speed-and-vulnerability-a103169a28d2
- https://access.redhat.com/security/cve/cve-2026-47784
- https://www.linkedin.com/posts/param-kalaria_cybersecurity-infosec-vulnerabilitymanagement-activity-7465284840020516865-pwAU
- https://blackkite.com/blog/focus-friday-tprm-insights-on-critical-vulnerabilities-in-langflow-freebsd-and-memcached
- https://gbhackers.com/memcached-sasl-flaw-enumeration-attacks/
- https://www.cvedetails.com/version/1215706/Memcached-Memcached-1.4.28.html
- https://hackviser.com/tactics/pentesting/services/memcached
- https://www.bleepingcomputer.com/news/security/proof-of-concept-code-for-memcached-ddos-attacks-published-online/
- https://www.exploit-db.com/exploits/40696
