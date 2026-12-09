---
title: 泛微ecology_weaver.file.SignatureDownLoad markId注入
cve: ''
severity: 高危
type: SQL注入
vendor: 泛微
product: 泛微ecology weaver
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/J-EuJXOc22JFfulXdC6jcsW8tBxJdvFm05C5WrBvKcBa-XiqV1xJMh7l5ZCFeBid1TVHT37iO9GulKWKTVD8MVI1XbkEu0vtrdCA7zUpvjHl
references:
- https://www.ddpoc.com/DVB-2021-2227.html
---

# 泛微ecology_weaver.file.SignatureDownLoad markId注入

> 数据来源：[BiuPoC](https://poc.biu.life/ti/J-EuJXOc22JFfulXdC6jcsW8tBxJdvFm05C5WrBvKcBa-XiqV1xJMh7l5ZCFeBid1TVHT37iO9GulKWKTVD8MVI1XbkEu0vtrdCA7zUpvjHl) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：泛微ecology weaver
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

泛微产品技术研发专注于协同管理软件领域，拥有自主知识产权的协同管理软件系列产品，并致力于以协同 OA为核心帮助企业构建全员统一的移动办公平台。其中泛微ecology存在注入，由于SignatureDownLoad类中未过滤markId，导致可以进行sql注入攻击，并且可通过union进行文件读取。目前，官方已经发布安全补丁修复漏洞，请前往https://www.weaver.com.cn/获取最新信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-2227.html
