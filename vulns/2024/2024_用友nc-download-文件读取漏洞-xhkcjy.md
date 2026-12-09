---
title: 用友NC download 文件读取漏洞
cve: ''
severity: 高危
type: 文件读取,HW-2024
vendor: 用友
product: 用友NC
published: '2024-08-15'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/XhkCJYG1C8lr5kHfEUfRxX9mNR9kDnpRIRcZyFUFuGK-ky8AJ9HnBGkN63SjJf9QrkdvXJRsh5lvqTm2Uhn9
references:
- https://github.com/zan8in/pocwiki/blob/main/%E7%94%A8%E5%8F%8BNC%E7%9A%84download%E6%96%87%E4%BB%B6%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://www.cnblogs.com/pursue-security/p/17764766.html
- https://blog.csdn.net/qq_44905116/article/details/135741511
- https://www.lmboke.com/archives/yong-you-nc-downcoursewareren-yi-wen-jian-du-qu
- https://cn-sec.com/archives/2232588.html
- https://mrxn.net/tag/%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96
- https://zone.huoxian.cn/d/194-nc
---

# 用友NC download 文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/XhkCJYG1C8lr5kHfEUfRxX9mNR9kDnpRIRcZyFUFuGK-ky8AJ9HnBGkN63SjJf9QrkdvXJRsh5lvqTm2Uhn9) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：文件读取,HW-2024
- **影响产品**：用友NC
- **收录日期**：2024-08-15
- **PoC 状态**：Not yet public

## 描述

用友网络是全球领先的企业与公共组织软件、云服务、金融服务提供商。提供营销、制造、财务、人力等产品与服务，帮助客户实现发展目标，进而推动商业和社会进步。其download接口存在任意文件读取漏洞，允许未经授权的攻击者读取服务器上任意文件或目录内容，会对系统造成危害。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/zan8in/pocwiki/blob/main/%E7%94%A8%E5%8F%8BNC%E7%9A%84download%E6%96%87%E4%BB%B6%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://www.cnblogs.com/pursue-security/p/17764766.html
- https://blog.csdn.net/qq_44905116/article/details/135741511
- https://www.lmboke.com/archives/yong-you-nc-downcoursewareren-yi-wen-jian-du-qu
- https://cn-sec.com/archives/2232588.html
- https://mrxn.net/tag/%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96
- https://zone.huoxian.cn/d/194-nc
