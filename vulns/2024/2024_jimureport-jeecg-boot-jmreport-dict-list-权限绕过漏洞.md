---
title: JimuReport /jeecg-boot/jmreport/dict/list 权限绕过漏洞
cve: ''
severity: 高危
type: 鉴权绕过
vendor: jeecg
product: JimuReport
published: '2024-09-12'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/_l7zK9QP9vvh-qWitLRVlNq0Q84GjryLy3cj570TD9SznOS5X3o-kuu5hK3Y6_RD_9PL0Q7Wc9eBy5uAbY0Mm2--_ZmmXDcGjt5g4j2jY3SKmg
references:
- https://github.com/jeecgboot/JimuReport/issues/2904
- https://y4tacker.github.io/2024/08/01/year/2024/8/%E6%B5%85%E6%9E%90JeecgBoot-jmreport%E6%9C%80%E6%96%B0%E6%9D%83%E9%99%90%E7%BB%95%E8%BF%87/
- https://www.hnitns.com/index.php?id=281
- https://cn-sec.com/archives/3178214.html
- https://www.wangsu.com/news/content/blog/3742
- https://github.com/jeecgboot/JimuReport/issues/2865
---

# JimuReport /jeecg-boot/jmreport/dict/list 权限绕过漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/_l7zK9QP9vvh-qWitLRVlNq0Q84GjryLy3cj570TD9SznOS5X3o-kuu5hK3Y6_RD_9PL0Q7Wc9eBy5uAbY0Mm2--_ZmmXDcGjt5g4j2jY3SKmg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：鉴权绕过
- **影响产品**：JimuReport
- **收录日期**：2024-09-12
- **PoC 状态**：Not yet public

## 描述

JimuReport是中国JEECG开源的一个免费报表工具。 JimuReport v1.7.8版本存在安全漏洞，该漏洞源于组件/jeecg-boot/jmreport/dict/list中存在问题，允许攻击者通过精心设计的GET请求提升权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/jeecgboot/JimuReport/issues/2904
- https://y4tacker.github.io/2024/08/01/year/2024/8/%E6%B5%85%E6%9E%90JeecgBoot-jmreport%E6%9C%80%E6%96%B0%E6%9D%83%E9%99%90%E7%BB%95%E8%BF%87/
- https://www.hnitns.com/index.php?id=281
- https://cn-sec.com/archives/3178214.html
- https://www.wangsu.com/news/content/blog/3742
- https://github.com/jeecgboot/JimuReport/issues/2865
