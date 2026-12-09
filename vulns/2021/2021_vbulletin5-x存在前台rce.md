---
title: vBulletin5.X存在前台RCE
cve: ''
severity: 高危
type: 远程命令执行
vendor: vbulletin
product: vBulletin
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/W0ityeVo8MnWYXicajOpvuBeNIb2zNQh4XOzIkjBApbF4GqKLcF7H6bi-2KAOoZXPhHZvQ
references:
- https://www.ddpoc.com/DVB-2021-2209.html
---

# vBulletin5.X存在前台RCE

> 数据来源：[BiuPoC](https://poc.biu.life/ti/W0ityeVo8MnWYXicajOpvuBeNIb2zNQh4XOzIkjBApbF4GqKLcF7H6bi-2KAOoZXPhHZvQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：远程命令执行
- **影响产品**：vBulletin
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

vBulletin 是世界上用户非常广泛的PHP论坛，很多大型论坛都选择vBulletin作为自己的社区。在Bulletin5.1.4-5.1.9版本，某些内部API处理Ajax请求时，未验证其来源，这可使攻击者无需身份验证调用继承自vB_Api及/core/vb/api/下任意类的任意公共方法，其中decodeArguments()方法内的unserialize()函数存在安全漏洞，可使攻击者在‘$args’变量中注入精心构造的任意对象，远程执行php代码，获取服务器权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-2209.html
