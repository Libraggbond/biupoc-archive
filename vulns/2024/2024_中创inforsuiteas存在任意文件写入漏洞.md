---
title: 中创InforSuiteAS存在任意文件写入漏洞
cve: ''
severity: 严重
type: 文件写入
vendor: ''
product: 中创InforSuiteAS
published: '2024-10-18'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/-DeW2u25zNIg-m4zNTOl5rKWEnPeFrnW1-jIYqIreHSOj_J-TgXRjrg7EETxINNW9G3aySvJw-5YOXFW7o_nt4pGhdab_LBzTuBK
references:
- https://www.inforbus.com/issue/issue.html
- https://avd.aliyun.com/detail?id=AVD-2023-1700123
- https://www.inforbus.com/InforSuiteAS-CNVD-2022-27364.html
- https://rasp.baidu.com/doc/usage/cve.html
---

# 中创InforSuiteAS存在任意文件写入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/-DeW2u25zNIg-m4zNTOl5rKWEnPeFrnW1-jIYqIreHSOj_J-TgXRjrg7EETxINNW9G3aySvJw-5YOXFW7o_nt4pGhdab_LBzTuBK) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件写入
- **影响产品**：中创InforSuiteAS
- **收录日期**：2024-10-18
- **PoC 状态**：Not yet public

## 描述

文件写入漏洞是指攻击者通过某种方式向服务器写入恶意文件，从而可能导致服务器被控制、数据被篡改或删除、服务被中断等严重后果。这种漏洞通常是由于应用程序对用户输入的文件名、路径或内容没有进行严格的验证和过滤，或者对文件上传功能的权限控制不够严格，使得攻击者能够上传恶意脚本或修改服务器上的文件。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.inforbus.com/issue/issue.html
- https://avd.aliyun.com/detail?id=AVD-2023-1700123
- https://www.inforbus.com/InforSuiteAS-CNVD-2022-27364.html
- https://rasp.baidu.com/doc/usage/cve.html
