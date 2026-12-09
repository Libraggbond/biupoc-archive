---
title: 百卓Smart uploadfile存在任意文件上传漏洞
cve: ''
severity: 严重
type: 任意文件上传
vendor: ''
product: 百卓Smart
published: '2025-09-01'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/3x5D4zrxVM-ZRwAxWcSG4Zyxj8ZkO177wQvEKoY3EO-LEj1ZlVMxEB35kX47SlDZMabe2mJdoXi6hQN0ZByRqdwzS2PmUuarqG-pCqUQWg
references:
- https://mrxn.net/jswz/baizhuosmart-uploadfile-rce.html
- https://cn-sec.com/archives/2854887.html
- https://cn-sec.com/archives/2478282.html
- https://www.ddpoc.com/DVB-2023-5071.html
- https://mrxn.net/jswz/baizhuosmart-licence-rce.html
- https://github.com/Ice-001/POC-eeeeeeeeee-code
- https://www.ddpoc.com/DVB-2023-4643.html
---

# 百卓Smart uploadfile存在任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/3x5D4zrxVM-ZRwAxWcSG4Zyxj8ZkO177wQvEKoY3EO-LEj1ZlVMxEB35kX47SlDZMabe2mJdoXi6hQN0ZByRqdwzS2PmUuarqG-pCqUQWg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：任意文件上传
- **影响产品**：百卓Smart
- **收录日期**：2025-09-01
- **PoC 状态**：Not yet public

## 描述

百卓Smart管理平台 uploadfile.php接口存在任意文件上传漏洞。未经身份验证的攻击者可以利用此漏洞上传恶意后门文件，执行任意指令，从而获得服务器权限并操纵服务器文件。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/baizhuosmart-uploadfile-rce.html
- https://cn-sec.com/archives/2854887.html
- https://cn-sec.com/archives/2478282.html
- https://www.ddpoc.com/DVB-2023-5071.html
- https://mrxn.net/jswz/baizhuosmart-licence-rce.html
- https://github.com/Ice-001/POC-eeeeeeeeee-code
- https://www.ddpoc.com/DVB-2023-4643.html
