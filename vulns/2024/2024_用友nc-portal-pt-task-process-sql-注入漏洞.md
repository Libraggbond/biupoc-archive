---
title: 用友NC /portal/pt/task/process SQL 注入漏洞
cve: ''
severity: 严重
type: SQL注入
vendor: 用友
product: 用友NC
published: '2024-11-29'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/dkn5e9_i8_DBElUwYaSlJ-gsgJE5DixnUkB7Bj4eImqXk8Xnpt9GX-ab0xAF6ECHxN7jugzWvPWsxiYTOF1E-lUsvKjGcg5DLLY
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BNC-process%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3487344.html
- https://blog.csdn.net/mashiro_hibiki/article/details/144143635
- https://cn-sec.com/archives/3434845.html
- https://cn-sec.com/archives/3441973.html
- https://axsec.blog.csdn.net/article/details/144021984
- https://www.cnvd.org.cn/flaw/show/CNVD-2025-01110
---

# 用友NC /portal/pt/task/process SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/dkn5e9_i8_DBElUwYaSlJ-gsgJE5DixnUkB7Bj4eImqXk8Xnpt9GX-ab0xAF6ECHxN7jugzWvPWsxiYTOF1E-lUsvKjGcg5DLLY) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入
- **影响产品**：用友NC
- **收录日期**：2024-11-29
- **PoC 状态**：Not yet public

## 描述

用友NC(UFIDA NC)是用友软件公司推出的一款企业级管理软件,主要用于帮助企业实现财务管理、供应链管理、生产管理、项目管理、人力资源管理等业务的集成管理。用友NC /process接口处存在SQL注入漏洞，未经身份认证的攻击者可通过该接口执行SQL语句获取敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BNC-process%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3487344.html
- https://blog.csdn.net/mashiro_hibiki/article/details/144143635
- https://cn-sec.com/archives/3434845.html
- https://cn-sec.com/archives/3441973.html
- https://axsec.blog.csdn.net/article/details/144021984
- https://www.cnvd.org.cn/flaw/show/CNVD-2025-01110
