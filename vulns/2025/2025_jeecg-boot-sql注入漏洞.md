---
title: Jeecg-Boot SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: jeecg
product: Jeecg
published: '2025-01-23'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/5EFFjl3Bhb9_ITf6jjjCVa5MhMV-ZNOvNRIFByjyv_Qs7pZ44woE-05v5RVEjYrMzNHs
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/JeecgBoot/JeecgBoot%E6%8E%A5%E5%8F%A3getTotalData%E5%AD%98%E5%9C%A8%E6%9C%AA%E6%8E%88%E6%9D%83SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E(CVE-2024-48307).md
- https://www.cnblogs.com/fuchangjiang/p/17676837.html
- https://zhuanlan.zhihu.com/p/1888282077968958078
- https://github.com/jeecgboot/JeecgBoot/issues/8335
- https://cloud.tencent.com/developer/article/2472068
- https://www.oscs1024.com/hd/MPS-2022-64236
- https://comate.baidu.com/zh/page/a1lfojt9jkp
- https://zhuanlan.zhihu.com/p/621166097
- https://github.com/jeecgboot/JeecgBoot/issues/4393
- https://cn-sec.com/archives/2040909.html
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/webapp/JeecgBoot-%E4%BC%81%E4%B8%9A%E7%BA%A7%E4%BD%8E%E4%BB%A3%E7%A0%81%E5%B9%B3%E5%8F%B0-qurestSql-SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E-CVE-2023-1454.md
- https://github.com/advisories/GHSA-mcw3-h5xg-r95m
- https://github.com/jeecgboot/JeecgBoot/issues/9572
- https://www.sentinelone.com/vulnerability-database/cve-2026-7290/
---

# Jeecg-Boot SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/5EFFjl3Bhb9_ITf6jjjCVa5MhMV-ZNOvNRIFByjyv_Qs7pZ44woE-05v5RVEjYrMzNHs) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：Jeecg
- **收录日期**：2025-01-23
- **PoC 状态**：Not yet public

## 描述

SQL注入漏洞是指攻击者通过在Web应用程序的输入字段中插入恶意SQL代码，从而绕过应用程序的安全措施，直接对数据库执行非法操作。这种漏洞通常发生在应用程序未对用户输入进行充分验证和过滤的情况下，使得攻击者能够获取、修改或删除数据库中的数据，甚至可能执行服务器上的任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/JeecgBoot/JeecgBoot%E6%8E%A5%E5%8F%A3getTotalData%E5%AD%98%E5%9C%A8%E6%9C%AA%E6%8E%88%E6%9D%83SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E(CVE-2024-48307).md
- https://www.cnblogs.com/fuchangjiang/p/17676837.html
- https://zhuanlan.zhihu.com/p/1888282077968958078
- https://github.com/jeecgboot/JeecgBoot/issues/8335
- https://cloud.tencent.com/developer/article/2472068
- https://www.oscs1024.com/hd/MPS-2022-64236
- https://comate.baidu.com/zh/page/a1lfojt9jkp
- https://zhuanlan.zhihu.com/p/621166097
- https://github.com/jeecgboot/JeecgBoot/issues/4393
- https://cn-sec.com/archives/2040909.html
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/webapp/JeecgBoot-%E4%BC%81%E4%B8%9A%E7%BA%A7%E4%BD%8E%E4%BB%A3%E7%A0%81%E5%B9%B3%E5%8F%B0-qurestSql-SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E-CVE-2023-1454.md
- https://github.com/advisories/GHSA-mcw3-h5xg-r95m
- https://github.com/jeecgboot/JeecgBoot/issues/9572
- https://www.sentinelone.com/vulnerability-database/cve-2026-7290/
