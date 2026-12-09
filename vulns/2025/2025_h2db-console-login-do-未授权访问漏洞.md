---
title: H2db console /login.do 未授权访问漏洞
cve: ''
severity: 高危
type: 未授权访问
vendor: ''
product: H2db console
published: '2025-09-12'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/yxsBOYrSVtSeI9M8iKVvMGUisjIRc6d8XQGtR8GTlP4xDTlghq3aDuygvwWOZPnn8W9liUkjTTYmCCuV0iUlFkw7h40-8fY
references:
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/database/H2-Database-Web-Console-%E6%9C%AA%E6%8E%88%E6%9D%83-JNDI-%E6%B3%A8%E5%85%A5-RCE-%E6%BC%8F%E6%B4%9E-CVE-2021-42392.md
- https://www.cnblogs.com/kalixcn/p/18165781
- https://zhuanlan.zhihu.com/p/661348133
- http://joker-vip.github.io/2021/08/10/H2%20%E6%95%B0%E6%8D%AE%E5%BA%93%20Web%20%E6%8E%A7%E5%88%B6%E5%8F%B0%E6%9C%AA%E6%8E%88%E6%9D%83%E8%AE%BF%E9%97%AE/
- https://blog.csdn.net/weixin_45366453/article/details/125525496
- https://zgao.top/h2-database-console-%E6%9C%AA%E6%8E%88%E6%9D%83%E8%AE%BF%E9%97%AEjndi%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E%E5%A4%8D%E7%8E%B0/
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/database/H2-Database-Web-Console-%E6%9C%AA%E6%8E%88%E6%9D%83-JDBC-%E6%94%BB%E5%87%BB%E5%AF%BC%E8%87%B4%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C-CVE-2022-23221.md
- https://juejin.cn/post/7387986462866685963
- https://www.leavesongs.com/PENETRATION/talk-about-h2database-rce.html
- https://blog.csdn.net/weixin_40602516/article/details/113265569
- https://qkl.seebug.org/vuldb/ssvid-99372
- https://github.com/Threekiii/Awesome-POC/blob/master/%E6%95%B0%E6%8D%AE%E5%BA%93%E6%BC%8F%E6%B4%9E/H2%20Database%20Web%20Console%20%E6%9C%AA%E6%8E%88%E6%9D%83%E8%AE%BF%E9%97%AE.md
- https://www.govcert.gov.hk/tc/alerts_detail.php?id=714
- https://www.anquanke.com/post/id/265407
- https://www.cnblogs.com/ArcherCY/p/17699288.html
- https://cn-sec.com/archives/2491717.html
- https://jfrog.com/blog/the-jndi-strikes-back-unauthenticated-rce-in-h2-database-console/
- https://www.sentinelone.com/vulnerability-database/cve-2021-42392/
---

# H2db console /login.do 未授权访问漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/yxsBOYrSVtSeI9M8iKVvMGUisjIRc6d8XQGtR8GTlP4xDTlghq3aDuygvwWOZPnn8W9liUkjTTYmCCuV0iUlFkw7h40-8fY) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：未授权访问
- **影响产品**：H2db console
- **收录日期**：2025-09-12
- **PoC 状态**：Not yet public

## 描述

H2 database是一款Java内存数据库，多用于单元测试。H2 database自带一个Web管理页面，在Spirng开发中，如果我们设置如下选项，即可允许外部用户访问Web管理页面，且没有鉴权。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/database/H2-Database-Web-Console-%E6%9C%AA%E6%8E%88%E6%9D%83-JNDI-%E6%B3%A8%E5%85%A5-RCE-%E6%BC%8F%E6%B4%9E-CVE-2021-42392.md
- https://www.cnblogs.com/kalixcn/p/18165781
- https://zhuanlan.zhihu.com/p/661348133
- http://joker-vip.github.io/2021/08/10/H2%20%E6%95%B0%E6%8D%AE%E5%BA%93%20Web%20%E6%8E%A7%E5%88%B6%E5%8F%B0%E6%9C%AA%E6%8E%88%E6%9D%83%E8%AE%BF%E9%97%AE/
- https://blog.csdn.net/weixin_45366453/article/details/125525496
- https://zgao.top/h2-database-console-%E6%9C%AA%E6%8E%88%E6%9D%83%E8%AE%BF%E9%97%AEjndi%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E%E5%A4%8D%E7%8E%B0/
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/database/H2-Database-Web-Console-%E6%9C%AA%E6%8E%88%E6%9D%83-JDBC-%E6%94%BB%E5%87%BB%E5%AF%BC%E8%87%B4%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C-CVE-2022-23221.md
- https://juejin.cn/post/7387986462866685963
- https://www.leavesongs.com/PENETRATION/talk-about-h2database-rce.html
- https://blog.csdn.net/weixin_40602516/article/details/113265569
- https://qkl.seebug.org/vuldb/ssvid-99372
- https://github.com/Threekiii/Awesome-POC/blob/master/%E6%95%B0%E6%8D%AE%E5%BA%93%E6%BC%8F%E6%B4%9E/H2%20Database%20Web%20Console%20%E6%9C%AA%E6%8E%88%E6%9D%83%E8%AE%BF%E9%97%AE.md
- https://www.govcert.gov.hk/tc/alerts_detail.php?id=714
- https://www.anquanke.com/post/id/265407
- https://www.cnblogs.com/ArcherCY/p/17699288.html
- https://cn-sec.com/archives/2491717.html
- https://jfrog.com/blog/the-jndi-strikes-back-unauthenticated-rce-in-h2-database-console/
- https://www.sentinelone.com/vulnerability-database/cve-2021-42392/
