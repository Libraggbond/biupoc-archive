---
title: JeecgBoot jmreport 认证绕过漏洞
cve: ''
severity: 中危
type: Info-Disclosure
vendor: jeecg
product: Jeecg
published: '2024-08-05'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Rp0dpqI3JGVnQbAN0YvSB_iCxJyuVsFaR3Q9f7UH8Kgs2fuVVyHeSJmtOJTn7wjfINbRkl7QEfa95nLpoOFgAw
references:
- https://www.wangsu.com/news/content/blog/3742
- https://y4tacker.github.io/2024/08/01/year/2024/8/%E6%B5%85%E6%9E%90JeecgBoot-jmreport%E6%9C%80%E6%96%B0%E6%9D%83%E9%99%90%E7%BB%95%E8%BF%87/
- https://github.com/jeecgboot/jimureport/issues/2865
- https://fuping.site/2024/08/10/Jmreport-Auth-Bypass-Mitigation/
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/JeecgBoot/jeecg-boot%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3jmLink%E6%9D%83%E9%99%90%E7%BB%95%E8%BF%87%E6%BC%8F%E6%B4%9E.md
- https://www.secevery.com/toBugInfo?id=1819563301860974593
- https://ilikeoyt.github.io/2024/08/13/jeecgboot-%E6%9D%83%E9%99%90%E7%BB%95%E8%BF%87-AviatorScript%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E/
- https://www.hnitns.com/index.php?id=281
- https://zhuanlan.zhihu.com/p/1888282077968958078
- https://www.cnblogs.com/tlnshuju/p/19314624
---

# JeecgBoot jmreport 认证绕过漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Rp0dpqI3JGVnQbAN0YvSB_iCxJyuVsFaR3Q9f7UH8Kgs2fuVVyHeSJmtOJTn7wjfINbRkl7QEfa95nLpoOFgAw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：Info-Disclosure
- **影响产品**：Jeecg
- **收录日期**：2024-08-05
- **PoC 状态**：Not yet public

## 描述

JeecgBoot jmreport存在认证绕过漏洞，该漏洞是由于接口对用户的权限校验不当导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.wangsu.com/news/content/blog/3742
- https://y4tacker.github.io/2024/08/01/year/2024/8/%E6%B5%85%E6%9E%90JeecgBoot-jmreport%E6%9C%80%E6%96%B0%E6%9D%83%E9%99%90%E7%BB%95%E8%BF%87/
- https://github.com/jeecgboot/jimureport/issues/2865
- https://fuping.site/2024/08/10/Jmreport-Auth-Bypass-Mitigation/
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/JeecgBoot/jeecg-boot%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3jmLink%E6%9D%83%E9%99%90%E7%BB%95%E8%BF%87%E6%BC%8F%E6%B4%9E.md
- https://www.secevery.com/toBugInfo?id=1819563301860974593
- https://ilikeoyt.github.io/2024/08/13/jeecgboot-%E6%9D%83%E9%99%90%E7%BB%95%E8%BF%87-AviatorScript%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E/
- https://www.hnitns.com/index.php?id=281
- https://zhuanlan.zhihu.com/p/1888282077968958078
- https://www.cnblogs.com/tlnshuju/p/19314624
