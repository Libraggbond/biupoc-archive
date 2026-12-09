---
title: 百卓网络智能管理平台web.php任意文件上传漏洞
cve: ''
severity: 高危
type: Code-execution
vendor: php
product: PHP
published: '2024-06-13'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/w44tk6OJiGNqcCGzvz9K9thUU13F8J2X10gTyWiHMK2KNN64MEXmXeksFcI-OVtkvkJ7VdHULZ9c2SdhJEVCnvrD7SG0QU6Lor9WyxD3a-5PCZnpLU2qVA
references:
- https://mrxn.net/jswz/baizhuosmart-licence-rce.html
- https://www.ddpoc.com/DVB-2023-5071.html
- https://blog.csdn.net/qq_60614981/article/details/133861337
- https://mrxn.net/jswz/baizhuosmart-uploadfile-rce.html
- https://cn-sec.com/archives/2854887.html
- https://www.cnvd.org.cn/flaw/show/CNVD-2021-51416
- https://www.cnvd.org.cn/flaw/show/CNVD-2020-28786
- https://www.cnvd.org.cn/flaw/show/CNVD-2021-51332
- https://www.cnvd.org.cn/flaw/show/CNVD-2021-34575
---

# 百卓网络智能管理平台web.php任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/w44tk6OJiGNqcCGzvz9K9thUU13F8J2X10gTyWiHMK2KNN64MEXmXeksFcI-OVtkvkJ7VdHULZ9c2SdhJEVCnvrD7SG0QU6Lor9WyxD3a-5PCZnpLU2qVA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：Code-execution
- **影响产品**：PHP
- **收录日期**：2024-06-13
- **PoC 状态**：Not yet public

## 描述

百卓网络智能管理平台存在任意文件上传漏洞。此漏洞是由于对用户上传的文件缺乏校验导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/baizhuosmart-licence-rce.html
- https://www.ddpoc.com/DVB-2023-5071.html
- https://blog.csdn.net/qq_60614981/article/details/133861337
- https://mrxn.net/jswz/baizhuosmart-uploadfile-rce.html
- https://cn-sec.com/archives/2854887.html
- https://www.cnvd.org.cn/flaw/show/CNVD-2021-51416
- https://www.cnvd.org.cn/flaw/show/CNVD-2020-28786
- https://www.cnvd.org.cn/flaw/show/CNVD-2021-51332
- https://www.cnvd.org.cn/flaw/show/CNVD-2021-34575
