---
title: ZZCMS /zhanting/index.php SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: ZCMS
published: '2025-03-07'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/h2PfX0MOVd143kO3hZdirCtZPCdge-CCeVKZwvjbD9LHgWiKfemod-hyAKKxzbmsrgItJrewyU-XCOrmVwa0ok6G
references:
- https://github.com/adysec/POC/blob/main/wpoc/zzcms/zzcms%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3index.php%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://adg.csdn.net/6973104b437a6b40336b7aa5.html
- https://cve.imfht.com/detail/CVE-2025-0565
- https://avd.aliyun.com/detail?id=AVD-2025-0565
- https://www.ddpoc.com/DVB-2025-8736.html
- https://github.com/En0t5/vul/blob/main/zzcms/zzcsm-sql-inject.md
- http://cn-sec.com/archives/4134041.html
- https://download.csdn.net/blog/column/12889570/145522169
---

# ZZCMS /zhanting/index.php SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/h2PfX0MOVd143kO3hZdirCtZPCdge-CCeVKZwvjbD9LHgWiKfemod-hyAKKxzbmsrgItJrewyU-XCOrmVwa0ok6G) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：ZCMS
- **收录日期**：2025-03-07
- **PoC 状态**：Not yet public

## 描述

SQL注入漏洞是指攻击者通过在Web应用程序的输入字段中插入恶意SQL代码，从而绕过应用程序的安全措施，直接对数据库执行非法操作。这种漏洞通常发生在应用程序未对用户输入进行充分验证和过滤的情况下，使得攻击者能够获取、修改或删除数据库中的数据，甚至可能执行服务器上的任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/adysec/POC/blob/main/wpoc/zzcms/zzcms%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3index.php%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://adg.csdn.net/6973104b437a6b40336b7aa5.html
- https://cve.imfht.com/detail/CVE-2025-0565
- https://avd.aliyun.com/detail?id=AVD-2025-0565
- https://www.ddpoc.com/DVB-2025-8736.html
- https://github.com/En0t5/vul/blob/main/zzcms/zzcsm-sql-inject.md
- http://cn-sec.com/archives/4134041.html
- https://download.csdn.net/blog/column/12889570/145522169
