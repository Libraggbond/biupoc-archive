---
title: django-s3file 路径遍历漏洞
cve: ''
severity: 严重
type: 路径遍历
vendor: djangoproject
product: Django
published: '2022-06-15'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/s2e-6BMc0WCimg-bgLAyNFnY9Jgl8DlgVmU4aNiSUYNERLh5MXf2bBU_qwM7hnhOOC4xiXQv2ZpL
references: []
---

# django-s3file 路径遍历漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/s2e-6BMc0WCimg-bgLAyNFnY9Jgl8DlgVmU4aNiSUYNERLh5MXf2bBU_qwM7hnhOOC4xiXQv2ZpL) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：路径遍历
- **影响产品**：Django
- **收录日期**：2022-06-15
- **PoC 状态**：Not yet public

## 描述

django-s3file是用于 Django 和 Amazon S3 的轻量级文件上传输入。 django-s3file 5.5.1之前版本存在路径遍历漏洞，该漏洞源于django-s3file可以遍历整个 AWS S3 存储桶，并且在大多数情况下可以访问或删除文件。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
