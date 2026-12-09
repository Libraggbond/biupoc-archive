---
title: open-scratch Teaching SQL注入漏洞
cve: ''
severity: 中危
type: SQL注入
vendor: ''
product: open-scratch
published: '2024-11-01'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/b48XZQQHjlDumUi2BCC81ZY2pYpQC-U4Nv-hD7MY56upmBBNc31MFdT18ifzyM0BOsU8PIz_9niPKVVduTc
references:
- https://stack.chaitin.com/vuldb/detail/28cc3556-be06-4ce7-a9a1-ee58efe4fc19
---

# open-scratch Teaching SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/b48XZQQHjlDumUi2BCC81ZY2pYpQC-U4Nv-hD7MY56upmBBNc31MFdT18ifzyM0BOsU8PIz_9niPKVVduTc) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：SQL注入
- **影响产品**：open-scratch
- **收录日期**：2024-11-01
- **PoC 状态**：Not yet public

## 描述

open-scratch Teaching是一个针对机构和学校提供的STEAM在线教育解决方案，它旨在为教师和学生提供一个创新的环境，让他们轻松地进行编程教学与学习。 open-scratch Teaching 2.7及之前版本存在安全漏洞，该漏洞源于组件URL Handler的文件/api/sys/ng-alain/getDictItemsByTable/会导致SQL注入。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/28cc3556-be06-4ce7-a9a1-ee58efe4fc19
