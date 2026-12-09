---
title: 泛微E-OFFICEV10全版本phar反序列化漏洞
cve: ''
severity: 严重
type: 命令执行
vendor: 泛微
product: 泛微E-OFFICEV10
published: '2024-07-10'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/dTDyVod2JRValSosTV5h-dmC3VNVTI3yIr3Fr5PbR9BUCkc3wAkqmHXtzVI48bJvmBBpeT-5nhYsFvHJXULsXzClRFLyA7HpYj5h
references:
- https://gobysec.net/updates#E-OFFICE
---

# 泛微E-OFFICEV10全版本phar反序列化漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/dTDyVod2JRValSosTV5h-dmC3VNVTI3yIr3Fr5PbR9BUCkc3wAkqmHXtzVI48bJvmBBpeT-5nhYsFvHJXULsXzClRFLyA7HpYj5h) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：命令执行
- **影响产品**：泛微E-OFFICEV10
- **收录日期**：2024-07-10
- **PoC 状态**：Not yet public

## 描述

泛微 E-Office 是一款标准化的协同 OA 办公软件，实行通用化产品设计，充分贴合企业管理需求，本着简洁易用、高效智能的原则，为企业快速打造移动化、无纸化、数字化的办公平台。泛微E-OFFICEV10通过向attachment/atuh-file接口上传恶意序列化数据.inc文件，之后在找到dingtalk/dingtalk-move反序列化触发点触发 phar 反序列化达到RCE操作。泛微E-OFFICEV10全版本RCE可直接获取OA系统服务器管理员权限，攻击者可利用该漏洞执行任意系统命令、获取系统数据库配置账号密码，并通过连接数据库获取OA管理员及所有用户账号密码、员工基本信息、公司组织架构，进入OA后台可自由添加删除人员账户、查看企业内部敏感文档，利用这些信息和账户身份进行鱼叉攻击、窃取企业机邮件和文档；还可以获取OA配置的邮件配置信息或VPN配置信息，攻击者可进行二次利用，会对企业内部安全造成重大安全隐患。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://gobysec.net/updates#E-OFFICE
