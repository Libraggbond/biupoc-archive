---
title: Jeecg-Boot 权限绕过漏洞
cve: ''
severity: 高危
type: 鉴权绕过
vendor: jeecg
product: Jeecg
published: '2023-02-12'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/9JaPqDUFvw2weR8XdDDd_H9HtrAPzzzcxVfpiwWfTaazPhtWnD_A1XayWzNuxVFJyQq5AXkSgpQ
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/JeecgBoot/jeecg-boot%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3jmLink%E6%9D%83%E9%99%90%E7%BB%95%E8%BF%87%E6%BC%8F%E6%B4%9E.md
- https://y4tacker.github.io/2024/08/01/year/2024/8/%E6%B5%85%E6%9E%90JeecgBoot-jmreport%E6%9C%80%E6%96%B0%E6%9D%83%E9%99%90%E7%BB%95%E8%BF%87/
- https://www.wangsu.com/news/content/blog/3742
- https://github.com/jeecgboot/JeecgBoot/issues/9196
- https://www.cnblogs.com/tlnshuju/p/19314624
- https://github.com/jeecgboot/JeecgBoot/issues/1516
- https://github.com/jeecgboot/JeecgBoot/issues/2256
- https://ilikeoyt.github.io/2024/08/13/jeecgboot-%E6%9D%83%E9%99%90%E7%BB%95%E8%BF%87-AviatorScript%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E/
- https://www.secevery.com/toBugInfo?id=1819563301860974593
---

# Jeecg-Boot 权限绕过漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/9JaPqDUFvw2weR8XdDDd_H9HtrAPzzzcxVfpiwWfTaazPhtWnD_A1XayWzNuxVFJyQq5AXkSgpQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：鉴权绕过
- **影响产品**：Jeecg
- **收录日期**：2023-02-12
- **PoC 状态**：Not yet public

## 描述

Jeecg-Boot是JeecgBoot社区的一款基于代码生成器的低代码平台。 jeecg-boot 2.4.5版本存在安全漏洞，该漏洞源于权限设置不安全。攻击者利用该漏洞通过uri:/sys/user/checkOnlyUser?username=admin获得升级的权限并查看敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/JeecgBoot/jeecg-boot%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3jmLink%E6%9D%83%E9%99%90%E7%BB%95%E8%BF%87%E6%BC%8F%E6%B4%9E.md
- https://y4tacker.github.io/2024/08/01/year/2024/8/%E6%B5%85%E6%9E%90JeecgBoot-jmreport%E6%9C%80%E6%96%B0%E6%9D%83%E9%99%90%E7%BB%95%E8%BF%87/
- https://www.wangsu.com/news/content/blog/3742
- https://github.com/jeecgboot/JeecgBoot/issues/9196
- https://www.cnblogs.com/tlnshuju/p/19314624
- https://github.com/jeecgboot/JeecgBoot/issues/1516
- https://github.com/jeecgboot/JeecgBoot/issues/2256
- https://ilikeoyt.github.io/2024/08/13/jeecgboot-%E6%9D%83%E9%99%90%E7%BB%95%E8%BF%87-AviatorScript%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E/
- https://www.secevery.com/toBugInfo?id=1819563301860974593
