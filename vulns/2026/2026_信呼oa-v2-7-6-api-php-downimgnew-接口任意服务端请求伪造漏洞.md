---
title: 信呼oa v2.7.6 api.php downimgnew 接口任意服务端请求伪造漏洞
cve: ''
severity: 低危
type: SSRF
vendor: ''
product: ''
published: '2026-08-13'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/uGHbQttdHBJON2JZTquhjGI13nPsonkqpkFl3rBZptsM9pxMGqToqc3OIcA6Zgev6BPbnEIZAU2hc5pR4UBl-M4GanSigHvVgyLYxD4fiHzg_Mvww-Ro9pSzC30CLDuofJxSlQk
references:
- https://www.ddpoc.com/DVB-2026-11608.html
---

# 信呼oa v2.7.6 api.php downimgnew 接口任意服务端请求伪造漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/uGHbQttdHBJON2JZTquhjGI13nPsonkqpkFl3rBZptsM9pxMGqToqc3OIcA6Zgev6BPbnEIZAU2hc5pR4UBl-M4GanSigHvVgyLYxD4fiHzg_Mvww-Ro9pSzC30CLDuofJxSlQk) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **漏洞类型**：SSRF
- **收录日期**：2026-08-13
- **PoC 状态**：Not yet public

## 描述

信呼oa v2.7.6版本存在SSRF漏洞，攻击者可控的 URL 传入 file_get_contents() 进行服务端拉取, 并将拉取到的响应体base64 编码后通过 data.result 字段原样回显 可读取内网响应与云元数据凭据

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2026-11608.html
