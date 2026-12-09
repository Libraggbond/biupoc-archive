---
title: 汉王e脸通综合管理平台 /manage/authMultiplePeople/getValidEmpForGroup.do SQL 注入漏洞
cve: ''
severity: 严重
type: AI,HW-2025,SQL注入
vendor: 汉王
product: 汉王e脸通
published: '2025-07-14'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/g2G7SpQ8CrbR3YxdawOQtrao-9TqjknPaYAYCfaxNCrUCPy5q9I_vlAOIYD7dOUXgX4hMBZiwOx4BTZWdI-u5u-URVSXyLn3BDl9E9JTfZUQss56xzo9YN5Ap1RUda6RixO_EhT4iDgzV6BqELJYJoD1pVVSCKgMqtne2uA
references:
- https://mrxn.net/jswz/hanvon-efacego-getValidEmpForGroup-sqli.html
- https://github.com/kk12-30/2025hvv
- https://nosec.org/m/share/5895.html
- https://github.com/Threekiii/Awesome-POC/blob/master/Web%E5%BA%94%E7%94%A8%E6%BC%8F%E6%B4%9E/%E6%B1%89%E7%8E%8B%E4%BA%BA%E8%84%B8%E8%80%83%E5%8B%A4%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F%20Check%20SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://adg.csdn.net/694cfdbb5b9f5f31781ac04d.html
- https://blog.csdn.net/murphysec/article/details/149058449
---

# 汉王e脸通综合管理平台 /manage/authMultiplePeople/getValidEmpForGroup.do SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/g2G7SpQ8CrbR3YxdawOQtrao-9TqjknPaYAYCfaxNCrUCPy5q9I_vlAOIYD7dOUXgX4hMBZiwOx4BTZWdI-u5u-URVSXyLn3BDl9E9JTfZUQss56xzo9YN5Ap1RUda6RixO_EhT4iDgzV6BqELJYJoD1pVVSCKgMqtne2uA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：AI,HW-2025,SQL注入
- **影响产品**：汉王e脸通
- **收录日期**：2025-07-14
- **PoC 状态**：Not yet public

## 描述

该漏洞存在于汉王e脸通综合管理平台的getValidEmpForGroup.do接口中，可能允许攻击者通过SQL注入方式获取数据库中的敏感信息，甚至可能导致数据库被完全控制，造成数据泄露和系统破坏。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/hanvon-efacego-getValidEmpForGroup-sqli.html
- https://github.com/kk12-30/2025hvv
- https://nosec.org/m/share/5895.html
- https://github.com/Threekiii/Awesome-POC/blob/master/Web%E5%BA%94%E7%94%A8%E6%BC%8F%E6%B4%9E/%E6%B1%89%E7%8E%8B%E4%BA%BA%E8%84%B8%E8%80%83%E5%8B%A4%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F%20Check%20SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://adg.csdn.net/694cfdbb5b9f5f31781ac04d.html
- https://blog.csdn.net/murphysec/article/details/149058449
