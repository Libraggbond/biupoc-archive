---
title: 泛微e-cology confirmDoMergeNew 后台任意文件下载漏洞
cve: ''
severity: 高危
type: 文件读取
vendor: 泛微
product: 泛微e-cology
published: '2024-09-25'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/wEX4QXdCqtigkhqsdn72dehJ_OXQ6Y8leG3gk9zKBS97W2iJEQjqOqk5EeP8hghI_4KyreLAXmOd8HChaeyVx71f9tN9j8HfDKh8WvldJaqKYfA9MBs19a4p
references:
- https://stack.chaitin.com/vuldb/detail/750ea929-5d63-4a67-a1b3-ed2e4c2f8b7a
---

# 泛微e-cology confirmDoMergeNew 后台任意文件下载漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/wEX4QXdCqtigkhqsdn72dehJ_OXQ6Y8leG3gk9zKBS97W2iJEQjqOqk5EeP8hghI_4KyreLAXmOd8HChaeyVx71f9tN9j8HfDKh8WvldJaqKYfA9MBs19a4p) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：文件读取
- **影响产品**：泛微e-cology
- **收录日期**：2024-09-25
- **PoC 状态**：Not yet public

## 描述

该漏洞存在于泛微e-cology的/api/doc/atom/confirmDoMergeNew接口，可修改imagefile表中的其他字段，泛微的文件上传会存放到这个表里，并且将文件全路径放到filerealpath中，文件下载的时候，会根据filerealpath读取路径。攻击者可利用此漏洞读取服务器中任意文件。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/750ea929-5d63-4a67-a1b3-ed2e4c2f8b7a
