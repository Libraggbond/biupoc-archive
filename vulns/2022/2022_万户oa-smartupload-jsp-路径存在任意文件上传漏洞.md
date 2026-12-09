---
title: 万户OA /smartUpload.jsp 路径存在任意文件上传漏洞
cve: ''
severity: 严重
type: 文件上传
vendor: 万户
product: Wanplus OA
published: '2022-04-26'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/rgA6OI4l37ZQbXC2lCbavUj6C6TSPreJz7lvEbtOZgVGOBptCewGKemjiRZK55tuYApRw1oBWTXeXZ0PatJheK7KBTWOghd2Vi712VospNfvlmjL0uvjqow
references:
- https://stack.chaitin.com/vuldb/detail/21633068-160d-4b3b-b2ea-a693a29971e8
---

# 万户OA /smartUpload.jsp 路径存在任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/rgA6OI4l37ZQbXC2lCbavUj6C6TSPreJz7lvEbtOZgVGOBptCewGKemjiRZK55tuYApRw1oBWTXeXZ0PatJheK7KBTWOghd2Vi712VospNfvlmjL0uvjqow) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件上传
- **影响产品**：Wanplus OA
- **收录日期**：2022-04-26
- **PoC 状态**：Not yet public

## 描述

万户OA smartUpload.jsp文件存在文件上传接口，且没有对文件类型进行过滤,导致任意文件上传漏洞

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/21633068-160d-4b3b-b2ea-a693a29971e8
