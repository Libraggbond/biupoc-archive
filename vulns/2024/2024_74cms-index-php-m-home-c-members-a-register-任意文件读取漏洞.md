---
title: 74cms /index.php?m=Home&c=Members&a=register 任意文件读取漏洞
cve: ''
severity: 高危
type: 文件读取
vendor: 74cms
product: 74cms
published: '2024-01-04'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/gHWJMLls-WO2xZmcPQoWJMvAXOnTlr0nYwoGsBe8LowAR-TwZHwljArPmn4U2FtQI1MsmNb9eYVilIH0vC3VTzrXx0_l5JnTF_cTjLZhA2goaNZqJb-CT8VNUcpZsz_B
references:
- https://github.com/ianxtianxt/74cms-upload
- https://github.com/apachecn/sec-learning/blob/master/docs/006.md
- https://wiki.96.mk/Web%E5%AE%89%E5%85%A8/74cms/74cms%20v4.2.126-%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E/
- https://github.com/Apibug/SecPost/blob/main/74cms%20v4.2.126-%E5%9B%A0%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E%E5%AF%BC%E8%87%B4%E7%9A%84%E4%BB%BB%E6%84%8F%E7%94%A8%E6%88%B7%E5%AF%86%E7%A0%81%E4%BF%AE%E6%94%B9%E6%BC%8F%E6%B4%9E.md
- https://laolisafe.com/3104.html
- https://wiki.96.mk/Web%E5%AE%89%E5%85%A8/74cms/74cms%20v4.2.3%20%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96/
- https://www.cnblogs.com/0dot7/p/17228527.html
- https://qkl.seebug.org/vuldb/ssvid-94147
---

# 74cms /index.php?m=Home&c=Members&a=register 任意文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/gHWJMLls-WO2xZmcPQoWJMvAXOnTlr0nYwoGsBe8LowAR-TwZHwljArPmn4U2FtQI1MsmNb9eYVilIH0vC3VTzrXx0_l5JnTF_cTjLZhA2goaNZqJb-CT8VNUcpZsz_B) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：文件读取
- **影响产品**：74cms
- **收录日期**：2024-01-04
- **PoC 状态**：Not yet public

## 描述

在74cms v4.2.26的/index.php?m=Home&c=Members&a=register处的cookie中的members_bind_info[temp_avatar]=处填写想读取的文件，例如：“../../../../Application/Common/Conf/db.php;”即可触发漏洞

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/ianxtianxt/74cms-upload
- https://github.com/apachecn/sec-learning/blob/master/docs/006.md
- https://wiki.96.mk/Web%E5%AE%89%E5%85%A8/74cms/74cms%20v4.2.126-%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E/
- https://github.com/Apibug/SecPost/blob/main/74cms%20v4.2.126-%E5%9B%A0%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E%E5%AF%BC%E8%87%B4%E7%9A%84%E4%BB%BB%E6%84%8F%E7%94%A8%E6%88%B7%E5%AF%86%E7%A0%81%E4%BF%AE%E6%94%B9%E6%BC%8F%E6%B4%9E.md
- https://laolisafe.com/3104.html
- https://wiki.96.mk/Web%E5%AE%89%E5%85%A8/74cms/74cms%20v4.2.3%20%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96/
- https://www.cnblogs.com/0dot7/p/17228527.html
- https://qkl.seebug.org/vuldb/ssvid-94147
