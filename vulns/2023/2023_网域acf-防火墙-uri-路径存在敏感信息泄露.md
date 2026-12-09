---
title: 网域ACF 防火墙 URI 路径存在敏感信息泄露
cve: ''
severity: 高危
type: 敏感信息泄露
vendor: ''
product: 网域ACF
published: '2023-03-14'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/iroaqXaxAvt1UjCh8trZY3NwHl1CfFjxJFp0Wdm_efU6xfm61-QxecgWUYFVauLUUVUBHulTuBIACyrhC0eljvBH-nW4_X4hLhCQU2jVMcHo
references:
- http://www.muchlab.com/html/6312591134.html
- http://www.netsys.cn/content/96.html
- http://word.baidu.com/view/d321705bac1ffc4ffe4733687e21af45b307fe18.html
- https://detail.zol.com.cn/firewall/index1209088.shtml
- https://mdr.skyeye.qianxin.com/forum/share/177
- https://support.huawei.com/enterprise/zh/doc/EDOC1100452826/ab0782e4
- https://support.huawei.com/enterprise/zh/doc/EDOC1100470112/ab0782e4
---

# 网域ACF 防火墙 URI 路径存在敏感信息泄露

> 数据来源：[BiuPoC](https://poc.biu.life/ti/iroaqXaxAvt1UjCh8trZY3NwHl1CfFjxJFp0Wdm_efU6xfm61-QxecgWUYFVauLUUVUBHulTuBIACyrhC0eljvBH-nW4_X4hLhCQU2jVMcHo) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：敏感信息泄露
- **影响产品**：网域ACF
- **收录日期**：2023-03-14
- **PoC 状态**：Not yet public

## 描述

NSYS 网域第二代防火墙ACF是面向应用层设计，能够精确识别用户、应用和内容，具备完整安全防护能力，能够全面替代传统防火墙，并具有强劲应用层处理能力的全新网络安全设备。 网域科技防火墙 ACF-200-1.0.0 存在账号密码泄露漏洞，攻击者通过查看前端源代码，可以获取密码的md5值, 解密后获取后台权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- http://www.muchlab.com/html/6312591134.html
- http://www.netsys.cn/content/96.html
- http://word.baidu.com/view/d321705bac1ffc4ffe4733687e21af45b307fe18.html
- https://detail.zol.com.cn/firewall/index1209088.shtml
- https://mdr.skyeye.qianxin.com/forum/share/177
- https://support.huawei.com/enterprise/zh/doc/EDOC1100452826/ab0782e4
- https://support.huawei.com/enterprise/zh/doc/EDOC1100470112/ab0782e4
