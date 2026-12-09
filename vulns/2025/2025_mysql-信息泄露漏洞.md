---
title: Mysql / 信息泄露漏洞
cve: ''
severity: 中危
type: 信息泄露
vendor: oracle
product: Mysql
published: '2025-06-20'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/NptnWemE-uKOcxJdOHqxwbM3JwS68_X4py3QLh3oN8Kd8hL0Qdc4781nAMRdLOKDF65263U
references:
- https://www.cy-tech.net/article/673.html
- https://www.secrss.com/articles/43081
- https://github.com/Threekiii/Awesome-POC/blob/master/OA%E4%BA%A7%E5%93%81%E6%BC%8F%E6%B4%9E/%E8%87%B4%E8%BF%9COA%20A6%20createMysql.jsp%20%E6%95%B0%E6%8D%AE%E5%BA%93%E6%95%8F%E6%84%9F%E4%BF%A1%E6%81%AF%E6%B3%84%E9%9C%B2.md
- https://avd.aliyun.com/product?prod=mysql
- https://www.anquanke.com/post/id/86577
- https://www.infoq.cn/article/G5EuHYT6i43w_ybjkYa3
- https://qkl.seebug.org/appdir/MySQL
- https://zone.ci/aliyun/ali_nvd/234472.html
- https://www.sentinelone.com/vulnerability-database/cve-2026-22001/
- https://www.sentinelone.com/vulnerability-database/cve-2026-22015/
- https://www.tenable.com/plugins/nessus/21632
- https://www.exploit-db.com/exploits/40337
- https://www.exploit-db.com/exploits/1742
- https://nvd.nist.gov/vuln/detail/CVE-2025-21579
- https://nvd.nist.gov/vuln/detail/CVE-2025-21491
---

# Mysql / 信息泄露漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/NptnWemE-uKOcxJdOHqxwbM3JwS68_X4py3QLh3oN8Kd8hL0Qdc4781nAMRdLOKDF65263U) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：信息泄露
- **影响产品**：Mysql
- **收录日期**：2025-06-20
- **PoC 状态**：Not yet public

## 描述

Mysql 是一种广泛使用的开源关系型数据库管理系统，常用于存储和管理结构化数据。在某些配置不当的情况下，Mysql 的 /mysql.initial.sql 文件可能被暴露在外部网络中，导致敏感信息泄露。该文件可能包含数据库的初始化脚本，其中包括默认账户、密码以及其他敏感配置信息，攻击者可以利用这些信息对系统进行未授权访问。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.cy-tech.net/article/673.html
- https://www.secrss.com/articles/43081
- https://github.com/Threekiii/Awesome-POC/blob/master/OA%E4%BA%A7%E5%93%81%E6%BC%8F%E6%B4%9E/%E8%87%B4%E8%BF%9COA%20A6%20createMysql.jsp%20%E6%95%B0%E6%8D%AE%E5%BA%93%E6%95%8F%E6%84%9F%E4%BF%A1%E6%81%AF%E6%B3%84%E9%9C%B2.md
- https://avd.aliyun.com/product?prod=mysql
- https://www.anquanke.com/post/id/86577
- https://www.infoq.cn/article/G5EuHYT6i43w_ybjkYa3
- https://qkl.seebug.org/appdir/MySQL
- https://zone.ci/aliyun/ali_nvd/234472.html
- https://www.sentinelone.com/vulnerability-database/cve-2026-22001/
- https://www.sentinelone.com/vulnerability-database/cve-2026-22015/
- https://www.tenable.com/plugins/nessus/21632
- https://www.exploit-db.com/exploits/40337
- https://www.exploit-db.com/exploits/1742
- https://nvd.nist.gov/vuln/detail/CVE-2025-21579
- https://nvd.nist.gov/vuln/detail/CVE-2025-21491
