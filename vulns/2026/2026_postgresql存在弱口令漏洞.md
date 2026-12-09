---
title: PostgreSQL存在弱口令漏洞
cve: ''
severity: 高危
type: 弱口令
vendor: postgresql
product: PostgreSQL
published: '2026-02-27'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/HnxM_rvQ2AlObQN7gicvARw4bhhCt1LtR1-MmzaUClWCNS98yZteCuyg5Z1CzXwT7V2I1Lb85dtr6w
references:
- https://rivers.chaitin.cn/blog/cq94lc10lnechd243lg0
- https://www.cnblogs.com/renhaoblog/p/15035230.html
- https://zhuanlan.zhihu.com/p/573271309
- https://cloud.tencent.com/developer/article/2186860
- https://www.modb.pro/db/85019
- https://blog.csdn.net/qq_51979295/article/details/133688962
- https://www.anquanke.com/post/id/86468
- https://blog.csdn.net/jihaichen/article/details/124434657
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/database/PostgreSQL-%E9%AB%98%E6%9D%83%E9%99%90%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E-CVE-2019-9193.md
- https://developer.aliyun.com/article/278946
- https://zhuanlan.zhihu.com/p/668522924
- https://blog.nashtechglobal.com/postgresql-security-how-weak-passwords-and-unencrypted-connections-invite-hackers/
- https://www.aquasec.com/blog/pg_mem-a-malware-hidden-in-the-postgres-processes/
---

# PostgreSQL存在弱口令漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/HnxM_rvQ2AlObQN7gicvARw4bhhCt1LtR1-MmzaUClWCNS98yZteCuyg5Z1CzXwT7V2I1Lb85dtr6w) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：弱口令
- **影响产品**：PostgreSQL
- **收录日期**：2026-02-27
- **PoC 状态**：Not yet public

## 描述

PostgreSQL存在弱口令漏洞，攻击者可以利用该漏洞获取数据库管理员权限，进而控制整个数据库。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://rivers.chaitin.cn/blog/cq94lc10lnechd243lg0
- https://www.cnblogs.com/renhaoblog/p/15035230.html
- https://zhuanlan.zhihu.com/p/573271309
- https://cloud.tencent.com/developer/article/2186860
- https://www.modb.pro/db/85019
- https://blog.csdn.net/qq_51979295/article/details/133688962
- https://www.anquanke.com/post/id/86468
- https://blog.csdn.net/jihaichen/article/details/124434657
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/database/PostgreSQL-%E9%AB%98%E6%9D%83%E9%99%90%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E-CVE-2019-9193.md
- https://developer.aliyun.com/article/278946
- https://zhuanlan.zhihu.com/p/668522924
- https://blog.nashtechglobal.com/postgresql-security-how-weak-passwords-and-unencrypted-connections-invite-hackers/
- https://www.aquasec.com/blog/pg_mem-a-malware-hidden-in-the-postgres-processes/
