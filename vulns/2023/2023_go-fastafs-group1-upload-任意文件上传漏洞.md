---
title: Go-fastafs /group1/upload 任意文件上传漏洞
cve: ''
severity: 严重
type: 文件上传
vendor: ''
product: Go-fastafs
published: '2023-04-03'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/cF-lfP8gIp4OPT8r-FIwv25m7onm6YJNpYfAhVyfPtHP7EmosCTr0IwhpbCxbsxVOM8zg0xMiVHy-b4HbI_s43y_huatg8jrHLVvsrQ
references:
- https://www.oscs1024.com/hd/MPS-2023-9358
- https://blog.csdn.net/spark7igniter/article/details/152401149
- https://blog.csdn.net/ttt77/article/details/155270418
- https://www.saury.net/comprehensive/docs/web-poc/page/7
- https://blog.csdn.net/purple/article/details/154894200
- https://blog.csdn.net/weixin_42524824/article/details/160612562
- https://www.sxcast.edu.cn/uploadfile/ueditor/file/202510/1761869308d5a4ea.pdf
---

# Go-fastafs /group1/upload 任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/cF-lfP8gIp4OPT8r-FIwv25m7onm6YJNpYfAhVyfPtHP7EmosCTr0IwhpbCxbsxVOM8zg0xMiVHy-b4HbI_s43y_huatg8jrHLVvsrQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件上传
- **影响产品**：Go-fastafs
- **收录日期**：2023-04-03
- **PoC 状态**：Not yet public

## 描述

go-fastdfs是一个简单的分布式文件系统(私有云存储)，具有无中心、高性能，高可靠，免维护等优点，支持断点续传，分块上传，小文件合并，自动同步，自动修复。 sjqzhang go-fastdfs 1.4.3版本及之前版本存在安全漏洞。攻击者利用该漏洞可以访问存储在web根文件夹之外的文件和目录。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.oscs1024.com/hd/MPS-2023-9358
- https://blog.csdn.net/spark7igniter/article/details/152401149
- https://blog.csdn.net/ttt77/article/details/155270418
- https://www.saury.net/comprehensive/docs/web-poc/page/7
- https://blog.csdn.net/purple/article/details/154894200
- https://blog.csdn.net/weixin_42524824/article/details/160612562
- https://www.sxcast.edu.cn/uploadfile/ueditor/file/202510/1761869308d5a4ea.pdf
