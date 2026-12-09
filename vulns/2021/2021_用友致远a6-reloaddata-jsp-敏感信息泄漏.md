---
title: 用友致远A6 reloadData.jsp-敏感信息泄漏
cve: ''
severity: 低危
type: 信息泄漏
vendor: 致远
product: 用友致远A6
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/I44zryZPV8X88NBu2blcr4zyOoznlebj1tB9QNalbeLgRQgiawIXCoMbOjcSrVxC99Pzcx8liEx83y8H1fsiYVBPYWnKpMd6T9G4
references:
- https://www.ddpoc.com/DVB-2021-1787.html
---

# 用友致远A6 reloadData.jsp-敏感信息泄漏

> 数据来源：[BiuPoC](https://poc.biu.life/ti/I44zryZPV8X88NBu2blcr4zyOoznlebj1tB9QNalbeLgRQgiawIXCoMbOjcSrVxC99Pzcx8liEx83y8H1fsiYVBPYWnKpMd6T9G4) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **漏洞类型**：信息泄漏
- **影响产品**：用友致远A6
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

【漏洞对象】用友致远A6用户管理系统 【漏洞描述】该产品在/yyoa/common/SelectPerson/reloadData.jsp文件出现信息泄露漏洞，可以看到一些敏感信息泄露的信息包括1）使用该系统用户的真实姓名、用户名、电话号码、邮箱、身份证、所在公司的部门、职位、工号等等2）传真服务器的配置信息（ip地址、登录用户名/明文密码）、FTP账号/明文密码、数据库的名称/数据库用户名/明文密码等

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-1787.html
