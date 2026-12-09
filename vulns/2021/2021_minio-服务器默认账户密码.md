---
title: Minio 服务器默认账户密码
cve: ''
severity: 高危
type: 弱口令
vendor: minio
product: MinIO
published: '2021-02-07'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/zJbfHw_ouHw4duTaqec9dbsspH24TS5ZpqTm3oHtU6X8M0USVDYaXPwM8pfJvyBR47GFm7uM1KtKwpLZ
references:
- https://www.ddpoc.com/DVB-2021-2312.html
---

# Minio 服务器默认账户密码

> 数据来源：[BiuPoC](https://poc.biu.life/ti/zJbfHw_ouHw4duTaqec9dbsspH24TS5ZpqTm3oHtU6X8M0USVDYaXPwM8pfJvyBR47GFm7uM1KtKwpLZ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：弱口令
- **影响产品**：MinIO
- **收录日期**：2021-02-07
- **PoC 状态**：Not yet public

## 描述

Minio是Apache License v2.0下发布的对象存储服务器。它与AmazonS3云存储服务兼容。它最适合存储非结构化数据，如照片，视频，日志文件，备份和容器/VM映像。对象的大小可以从几KB到最大5TB。Minio服务器足够轻，可以与应用程序堆栈捆绑在一起，类似于NodeJS，Redis和MySQL。Minio服务器存在默认账密：AccessKey:minioadmin ，SecretKey: minioadmin。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-2312.html
