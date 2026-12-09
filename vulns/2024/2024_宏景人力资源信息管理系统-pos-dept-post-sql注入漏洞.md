---
title: 宏景人力资源信息管理系统 pos_dept_post SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 宏景
product: 宏景人力资源信息管理系统
published: '2024-06-17'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/_9O2ouQQD5X3ckz_kc7JsJCew4yixw9xxbNsW7Sbr9154UFjePUpXvhwA7yHE84q1sH97JdRqX2ZH5d3PiYJaJGhQsIYo_2-FcLtiZ8jBMzka_gPV6_AFLDcHVq8
references:
- https://cn-sec.com/archives/2808928.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E5%AE%8F%E6%99%AFOA/%E5%AE%8F%E6%99%AFeHR%E4%BA%BA%E5%8A%9B%E8%B5%84%E6%BA%90%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3getSdutyTree%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.cnblogs.com/pa0fu/p/18245820
- https://gitea.com/Run0nceEx/POC/src/branch/main/%E5%AE%8F%E6%99%AFOA/%E5%AE%8F%E6%99%AFeHR-pos_dept_post%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/2994274.html
- https://blog.csdn.net/wan___she__pi/article/details/137012899
- https://www.cnvd.org.cn/flaw/show/CNVD-2025-08629
---

# 宏景人力资源信息管理系统 pos_dept_post SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/_9O2ouQQD5X3ckz_kc7JsJCew4yixw9xxbNsW7Sbr9154UFjePUpXvhwA7yHE84q1sH97JdRqX2ZH5d3PiYJaJGhQsIYo_2-FcLtiZ8jBMzka_gPV6_AFLDcHVq8) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：宏景人力资源信息管理系统
- **收录日期**：2024-06-17
- **PoC 状态**：Not yet public

## 描述

SQL注入漏洞是指攻击者通过在Web应用程序的输入字段中插入恶意SQL代码，从而绕过应用程序的安全措施，直接对数据库执行非法操作。这种漏洞通常发生在应用程序未对用户输入进行充分验证和过滤的情况下，使得攻击者能够获取、修改或删除数据库中的数据，甚至可能执行服务器上的任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cn-sec.com/archives/2808928.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E5%AE%8F%E6%99%AFOA/%E5%AE%8F%E6%99%AFeHR%E4%BA%BA%E5%8A%9B%E8%B5%84%E6%BA%90%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3getSdutyTree%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.cnblogs.com/pa0fu/p/18245820
- https://gitea.com/Run0nceEx/POC/src/branch/main/%E5%AE%8F%E6%99%AFOA/%E5%AE%8F%E6%99%AFeHR-pos_dept_post%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/2994274.html
- https://blog.csdn.net/wan___she__pi/article/details/137012899
- https://www.cnvd.org.cn/flaw/show/CNVD-2025-08629
