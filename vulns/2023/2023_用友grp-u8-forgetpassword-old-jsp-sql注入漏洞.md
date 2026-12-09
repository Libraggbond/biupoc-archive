---
title: 用友GRP-U8 forgetPassword_old.jsp SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 用友
product: 用友GRP-U8
published: '2023-10-16'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/fZMSfhHykUBPrcMX1SHnHR-hH6yrL7Sohg2jh7FFyMl02ehNSYgGTPjqPhdrM00U-T-0cplyUW_frbHF3PKXe752FRfsKRGKUlIHAw
references:
- https://blog.csdn.net/jjjj1029056414/article/details/135950946
- https://stack.chaitin.com/poc/detail/3777
- https://cn-sec.com/archives/2483256.html
- https://zhi.oscs1024.com/5403.html
- https://www.oscs1024.com/hd/MPS-u37w-cdit
- https://blog.csdn.net/weixin_43567873/article/details/136523500
---

# 用友GRP-U8 forgetPassword_old.jsp SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/fZMSfhHykUBPrcMX1SHnHR-hH6yrL7Sohg2jh7FFyMl02ehNSYgGTPjqPhdrM00U-T-0cplyUW_frbHF3PKXe752FRfsKRGKUlIHAw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：用友GRP-U8
- **收录日期**：2023-10-16
- **PoC 状态**：Not yet public

## 描述

用友GRP-U8 forgetPassword_old.jsp 路径存在SQL注入漏洞，攻击者利用此漏洞可以获取数据库敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://blog.csdn.net/jjjj1029056414/article/details/135950946
- https://stack.chaitin.com/poc/detail/3777
- https://cn-sec.com/archives/2483256.html
- https://zhi.oscs1024.com/5403.html
- https://www.oscs1024.com/hd/MPS-u37w-cdit
- https://blog.csdn.net/weixin_43567873/article/details/136523500
