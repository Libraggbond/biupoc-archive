---
title: phpmyadmin_2.8-本地文件包含漏洞
cve: ''
severity: 高危
type: 本地文件包含
vendor: php
product: PHP
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/sbLo19fH0w0R7IP6kY6Rt6E823cYTAehfW9qOlBLucGpH-eunqK8325kc5mRw--NcOkWYm63uyTepveFEdomelI_
references:
- https://www.ddpoc.com/DVB-2021-1349.html
---

# phpmyadmin_2.8-本地文件包含漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/sbLo19fH0w0R7IP6kY6Rt6E823cYTAehfW9qOlBLucGpH-eunqK8325kc5mRw--NcOkWYm63uyTepveFEdomelI_) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：本地文件包含
- **影响产品**：PHP
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

【漏洞对象】phpmyadmin_2.8 【涉及版本】v2.8 【漏洞描述】 本地文件包含：1.包含本地敏感的文件，如：Web应用、数据库配置文件、config文件。 2.配合上传漏洞和目录遍历漏洞可导致系统沦陷。 远程文件包含:加载有害的远程内容，影响程序运行。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-1349.html
