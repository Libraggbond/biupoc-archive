---
title: 深科特LEAN MES PrintUpdate.aspx存在任意文件读取漏洞
cve: ''
severity: 高危
type: 任意文件读取
vendor: 深科特
product: 深科特LEAN MES
published: '2026-03-13'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/LORR35ZWmVn7FJ7xiiuSrEhkJCPGFjmGMLGzDbWw-ruEOWtsj80l1-L85KeNF3GZ-_9in0aj7BYjk-v4VEq5EMbnp4WJpWUXH3XgLTB9QvBwx0khuoZ0Wz955w
references:
- https://www.ddpoc.com/DVB-2026-10950.html
- https://www.hacktwohub.com/4517.html
- https://mrxn.net/jswz/lean-mes-PrintUpdate-fileupload-rce-fileread.html
- https://www.ddpoc.com/DVB-2026-10949.html
- https://mrxn.net/tag/%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96
- https://github.com/Mr-xn/Penetration_Testing_POC/blob/master/README.md
---

# 深科特LEAN MES PrintUpdate.aspx存在任意文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/LORR35ZWmVn7FJ7xiiuSrEhkJCPGFjmGMLGzDbWw-ruEOWtsj80l1-L85KeNF3GZ-_9in0aj7BYjk-v4VEq5EMbnp4WJpWUXH3XgLTB9QvBwx0khuoZ0Wz955w) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：任意文件读取
- **影响产品**：深科特LEAN MES
- **收录日期**：2026-03-13
- **PoC 状态**：Not yet public

## 描述

深科特LEANMES中的PrintUpdate.aspx页面存在任意文件读取漏洞。该漏洞由于在处理文件下载请求时，未对传入的文件路径进行严格校验，使得攻击者可以通过构造恶意请求，绕过正常的权限控制，从而读取服务器上任意敏感文件。建议开发人员立即加强参数验证和过滤，限制文件访问范围，并对服务器文件目录权限进行合理设置，以降低信息泄露风险。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2026-10950.html
- https://www.hacktwohub.com/4517.html
- https://mrxn.net/jswz/lean-mes-PrintUpdate-fileupload-rce-fileread.html
- https://www.ddpoc.com/DVB-2026-10949.html
- https://mrxn.net/tag/%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96
- https://github.com/Mr-xn/Penetration_Testing_POC/blob/master/README.md
