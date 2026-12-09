---
title: 联软安渡UniNXG /UniExServices/link/queryLinklnfo SQL 注入漏洞
cve: ''
severity: 高危
type: SQL注入,盲注
vendor: ''
product: 联软安渡UniNXG
published: '2026-04-14'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/WV4BZsrUO-4pAKrVXWusjjYYSrJFBgSKv8HnPF0cOGXfTEGUhaY45BbYd9oZ358pj_X-UdID2c2Nqqi2kHmBq5SsVhzKULu6DM7F7MlixUz2PC1zDBq4_pJjElzD
references:
- https://github.com/adysec/POC/blob/main/wpoc/%E8%81%94%E8%BD%AF/%E8%81%94%E8%BD%AF%E5%AE%89%E6%B8%A1%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3queryLinklnfo%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.cnvd.org.cn/flaw/show/CNVD-2025-10228
- https://avd.aliyun.com/detail?id=AVD-2025-1805621
- https://cn-sec.com/archives/2993090.html
- https://rivers.chaitin.cn/blog/cqj64h90lnedo7thptng
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E8%81%94%E8%BD%AF/%E8%81%94%E8%BD%AF%E5%AE%89%E6%B8%A1%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3queryLinklnfo%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3006038.html
---

# 联软安渡UniNXG /UniExServices/link/queryLinklnfo SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/WV4BZsrUO-4pAKrVXWusjjYYSrJFBgSKv8HnPF0cOGXfTEGUhaY45BbYd9oZ358pj_X-UdID2c2Nqqi2kHmBq5SsVhzKULu6DM7F7MlixUz2PC1zDBq4_pJjElzD) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入,盲注
- **影响产品**：联软安渡UniNXG
- **收录日期**：2026-04-14
- **PoC 状态**：Not yet public

## 描述

联软安渡UniNXG是深圳市联软科技股份有限公司推出的企业级零信任网络安全访问管理平台，采用零信任架构理念，提供安全接入、身份认证、访问控制、终端安全管理等功能，帮助企业实现安全的远程办公和分支互联，广泛应用于金融、政府、能源、制造等行业。联软安渡UniNXG的/UniExServices/link/queryLinklnfo接口存在SQL时间盲注漏洞，攻击者可以通过构造恶意的address参数，利用PostgreSQL的PG_SLEEP函数进行时间延迟注入，从而逐位猜解数据库敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/adysec/POC/blob/main/wpoc/%E8%81%94%E8%BD%AF/%E8%81%94%E8%BD%AF%E5%AE%89%E6%B8%A1%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3queryLinklnfo%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.cnvd.org.cn/flaw/show/CNVD-2025-10228
- https://avd.aliyun.com/detail?id=AVD-2025-1805621
- https://cn-sec.com/archives/2993090.html
- https://rivers.chaitin.cn/blog/cqj64h90lnedo7thptng
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E8%81%94%E8%BD%AF/%E8%81%94%E8%BD%AF%E5%AE%89%E6%B8%A1%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3queryLinklnfo%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3006038.html
