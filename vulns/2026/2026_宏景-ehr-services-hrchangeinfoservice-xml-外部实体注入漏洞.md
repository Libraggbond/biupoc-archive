---
title: 宏景 eHR /services/HrChangeInfoService XML 外部实体注入漏洞
cve: ''
severity: 高危
type: XML外部实体注入
vendor: 宏景
product: 宏景eHR
published: '2026-05-29'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/DA3FIJcuassMkpg35fqugI4KSXl8Sn4XoxEwIK-0E4ohk2DE4ik-HmMt8pkulkOzQ7y7SCC9wAVWHW-eaSPF6t7FCMhDokv1k7Rle6OzN9EUFfszL6RElxQgwSc
references:
- https://zone.ci/secarticles/wx/498346.html
- https://yunpan.plus/t/13060-1-1
- https://cn-sec.com/archives/4184560.html
- https://cn-sec.com/archives/1001030.html
- https://cn-sec.com/archives/4144575.html
---

# 宏景 eHR /services/HrChangeInfoService XML 外部实体注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/DA3FIJcuassMkpg35fqugI4KSXl8Sn4XoxEwIK-0E4ohk2DE4ik-HmMt8pkulkOzQ7y7SCC9wAVWHW-eaSPF6t7FCMhDokv1k7Rle6OzN9EUFfszL6RElxQgwSc) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：XML外部实体注入
- **影响产品**：宏景eHR
- **收录日期**：2026-05-29
- **PoC 状态**：Not yet public

## 描述

HJSOFT eHR是宏景软件推出的人力资源管理系统，提供人事管理、薪酬管理、考勤管理、绩效管理等核心功能，广泛应用于企事业单位的人力资源信息化建设。HJSOFT eHR /services/HrChangeInfoService 接口存在XML外部实体注入漏洞，攻击者可通过构造恶意XML实体发起SSRF攻击或读取服务器敏感文件。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://zone.ci/secarticles/wx/498346.html
- https://yunpan.plus/t/13060-1-1
- https://cn-sec.com/archives/4184560.html
- https://cn-sec.com/archives/1001030.html
- https://cn-sec.com/archives/4144575.html
