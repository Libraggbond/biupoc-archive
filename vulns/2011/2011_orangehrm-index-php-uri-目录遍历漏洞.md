---
title: OrangeHRM index.php 'uri'目录遍历漏洞
cve: ''
severity: 中危
type: 路径遍历
vendor: ''
product: OrangeHRM
published: '2011-04-27'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/dgbhFwl0Dkl_V1bpPAYkx3vPmsGBPjSm_q357OEXvyu2evEFPwYjhHWPMz5Y2DIrX3Gs3hhqR0qohtiAkzrRe1vg8Gk
references: []
---

# OrangeHRM index.php 'uri'目录遍历漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/dgbhFwl0Dkl_V1bpPAYkx3vPmsGBPjSm_q357OEXvyu2evEFPwYjhHWPMz5Y2DIrX3Gs3hhqR0qohtiAkzrRe1vg8Gk) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：路径遍历
- **影响产品**：OrangeHRM
- **收录日期**：2011-04-27
- **PoC 状态**：Not yet public

## 描述

OrangeHRM是美国OrangeHRM公司的一套全面的人力资源管理系统（HRM）。该系统支持雇员资料管理、员工自服务、考勤等。 OrangeHRM 2.6.0.1版本的index.php中存在目录遍历漏洞。远程攻击者可以借助uri参数中的目录遍历序列，包含并执行任意本地文件。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
