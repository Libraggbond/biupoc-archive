---
title: Mozilla Firefox/Thunderbird/SeaMonkey nsCSSValue::Array索引整数溢出漏洞
cve: ''
severity: 严重
type: 整数溢出
vendor: ''
product: Mozilla Firefox
published: '2010-07-31'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/uBlDpkSnPjlons4o0c8GFuN7N4xnoe6IGMsEBjNy2Zjn7vKFtBIs6F2X3EVMTNKQW8iJfa_3GAQlE4iIlBajOk3lZsyGpufu69JYBMdEWxc9JvAMPSneQD4f1L6pVgWOIJ27rMSIaa9Z5Q
references:
- https://stack.chaitin.com/vuldb/detail/d60dfa92-2ac6-4015-86bf-bc4c1c431156
---

# Mozilla Firefox/Thunderbird/SeaMonkey nsCSSValue::Array索引整数溢出漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/uBlDpkSnPjlons4o0c8GFuN7N4xnoe6IGMsEBjNy2Zjn7vKFtBIs6F2X3EVMTNKQW8iJfa_3GAQlE4iIlBajOk3lZsyGpufu69JYBMdEWxc9JvAMPSneQD4f1L6pVgWOIJ27rMSIaa9Z5Q) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：整数溢出
- **影响产品**：Mozilla Firefox
- **收录日期**：2010-07-31
- **PoC 状态**：Not yet public

## 描述

Mozilla Firefox是美国Mozilla基金会开发的一款开源Web浏览器。Thunderbird是美国Mozilla基金会开发的从Mozilla Application Suite独立出来的电子邮件客户端软件，支持IMAP、POP邮件协议以及HTML邮件格式。Mozilla SeaMonkey是美国Mozilla基金会开发的一个免费、开源以及跨平台的网络套装软件。 Mozilla Firefox 3.5.11之前的3.5.x版本和3.6.7之前的3.6.x版本，Thunderbird 3.0.6之前的3.0.x版本和3.1.1之前的3.1.x版本以及SeaMonkey 2.0.6之前版本中的array 类中存在整数溢出漏洞。远程攻击者可以在数组分配时，将一个值用作16位整数，之后在迭代中用作了32位。当CSS值数据传播该数组的时候，就可能写过缓冲区的末尾，导致执行受控的内存。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/d60dfa92-2ac6-4015-86bf-bc4c1c431156
