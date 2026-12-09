---
title: 亿赛通 XStream 不安全的反序列化漏洞
cve: ''
severity: 高危
type: Code-execution
vendor: xstream_project
product: XStream
published: '2024-07-18'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/OjhzeFVKbpa0AgFpwiF2fkFZrAtDTYgBlmlI_F4UwNWW514DmgqL4r-ZYCxhVJkaHZtQ9grQlR1F6-vOxl6GQGYjhIlyQ_DBTblE
references:
- https://github.com/0xf4n9x/CDGXStreamDeserRCE
- https://0xf4n9x.github.io/cdg-xstream-deserialization-arbitrary-file-upload.html
- https://cn-sec.com/archives/3050512.html
- https://www.ddpoc.com/DVB-2023-5144.html
- https://blog.csdn.net/m0_71744044/article/details/140136111
- https://x.threatbook.com/v5/article?threatInfoID=98700
- https://cn.t00ls.com/articles-62665.html
- https://www.cnblogs.com/Zephyr07/articles/19025027
---

# 亿赛通 XStream 不安全的反序列化漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/OjhzeFVKbpa0AgFpwiF2fkFZrAtDTYgBlmlI_F4UwNWW514DmgqL4r-ZYCxhVJkaHZtQ9grQlR1F6-vOxl6GQGYjhIlyQ_DBTblE) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：Code-execution
- **影响产品**：XStream
- **收录日期**：2024-07-18
- **PoC 状态**：Not yet public

## 描述

亿赛通 XStream组件中存在不安全的反序列化漏洞。该漏洞是由于多个接口对用户输入验证不足导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/0xf4n9x/CDGXStreamDeserRCE
- https://0xf4n9x.github.io/cdg-xstream-deserialization-arbitrary-file-upload.html
- https://cn-sec.com/archives/3050512.html
- https://www.ddpoc.com/DVB-2023-5144.html
- https://blog.csdn.net/m0_71744044/article/details/140136111
- https://x.threatbook.com/v5/article?threatInfoID=98700
- https://cn.t00ls.com/articles-62665.html
- https://www.cnblogs.com/Zephyr07/articles/19025027
