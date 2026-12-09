---
title: 泛微eOFFice8 PHP版本UploadFile.php文件上传漏洞
cve: ''
severity: 严重
type: 任意文件上传
vendor: 泛微
product: 泛微eOFFice8
published: '2021-07-29'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/WvjtQoLFCWRn89Vp6zoet853djr5NYcy9YTFb5KXRmjbomznYdm6Y_YPai7Sf2rhzcp71wWYzoHyohYCs40FyJONdPdBxkHk0EOwRTqZpWBwea4
references:
- https://www.ddpoc.com/DVB-2021-2635.html
---

# 泛微eOFFice8 PHP版本UploadFile.php文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/WvjtQoLFCWRn89Vp6zoet853djr5NYcy9YTFb5KXRmjbomznYdm6Y_YPai7Sf2rhzcp71wWYzoHyohYCs40FyJONdPdBxkHk0EOwRTqZpWBwea4) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：任意文件上传
- **影响产品**：泛微eOFFice8
- **收录日期**：2021-07-29
- **PoC 状态**：Not yet public

## 描述

在/general/index/UploadFile.php中上传文件过滤不严格导致允许无限制地上传文件，攻击者可以通过该漏洞直接获取网站权限

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-2635.html
