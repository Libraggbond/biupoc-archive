---
title: kindeditor编辑器4.1.10 file_manager_json.php-目录遍历
cve: ''
severity: 低危
type: 目录遍历
vendor: ''
product: kindeditor编辑器4.1.10
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/4kk7Zpd8FwCcvjkqfTflvrixji7zn3vccM0x3V-el70UnpNm_Pp7zQ8BX6XOaT5vqncsue3mMJf9dH4oSwIt3T5_s-99a8y2nAwTYq7Bi9ZZYkvEneOL
references:
- https://www.ddpoc.com/DVB-2021-1193.html
---

# kindeditor编辑器4.1.10 file_manager_json.php-目录遍历

> 数据来源：[BiuPoC](https://poc.biu.life/ti/4kk7Zpd8FwCcvjkqfTflvrixji7zn3vccM0x3V-el70UnpNm_Pp7zQ8BX6XOaT5vqncsue3mMJf9dH4oSwIt3T5_s-99a8y2nAwTYq7Bi9ZZYkvEneOL) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **漏洞类型**：目录遍历
- **影响产品**：kindeditor编辑器4.1.10
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

【漏洞对象】kindeditor编辑器 【涉及版本】4.1.10 file_manager_json.php 【漏洞描述】 KindEditor是一套开源的在线HTML编辑器，主要用于让用户在网站上获得所见即所得编辑效果，开发人员可以用 KindEditor把传统的多行文本输入框(textarea)替换为可视化的富文本输入框。在版本4.1.10存在目录遍历漏洞，在file_manager_json.php页面的path参数没有进行安全过滤，一旦攻击者输入系统绝对路径，就可以读取任意目录，首先目录遍历。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-1193.html
