---
title: Linux kernel fs/proc/array.c do_task_stat函数信息泄露漏洞
cve: ''
severity: 低危
type: 未授权访问
vendor: ''
product: Linux kernel
published: '2011-07-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/diwELF9DrZ4kksdLy7y7ZhfQ3NAgMhLRiTG6J9Ez7YQ0MjOKbSnoI1dG7ywW5fg6XdJhE8YvMlkKG8219HLWP75kWGhzE203t8GwKxCZybonIulW55L8D9XgALY
references:
- https://stack.chaitin.com/vuldb/detail/16b225e8-79d7-4c7e-9d40-7312f7ef101d
---

# Linux kernel fs/proc/array.c do_task_stat函数信息泄露漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/diwELF9DrZ4kksdLy7y7ZhfQ3NAgMhLRiTG6J9Ez7YQ0MjOKbSnoI1dG7ywW5fg6XdJhE8YvMlkKG8219HLWP75kWGhzE203t8GwKxCZybonIulW55L8D9XgALY) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **漏洞类型**：未授权访问
- **影响产品**：Linux kernel
- **收录日期**：2011-07-19
- **PoC 状态**：Not yet public

## 描述

Linux kernel是美国Linux基金会发布的开源操作系统Linux所使用的内核。NFSv4 implementation是其中的一个分布式文件系统协议。 Linux kernel 2.6.39-rc1之前版本的fs/proc/array.c中的do_task_stat函数不能执行预期的uid检查。本地用户可通过读取已执行PIE二进制进程的/proc/#####/stat文件中的start_code和end_code域击败ASLR保护机制。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/16b225e8-79d7-4c7e-9d40-7312f7ef101d
