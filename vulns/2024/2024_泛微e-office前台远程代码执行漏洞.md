---
title: 泛微e-office前台远程代码执行漏洞
cve: ''
severity: 严重
type: 远程代码执行
vendor: 泛微
product: 泛微eoffice
published: '2024-09-25'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/-zOzugQtE-CkmfB5YWTbKTQ8pof7loP-nlbg3f_1ogywKL3naHnRv4Q_espaWlcyfZxeIZEefbtrNKmsmHB-xaELoriTTCc
references:
- https://stack.chaitin.com/vuldb/detail/afee0435-c717-4ff8-bb3c-a587485d118a
- https://blog.csdn.net/qq_53003652/article/details/133656975
- http://nic.cqrk.edu.cn/2023_11/28_10/content-42389.html
- https://www.ctfiot.com/140787.html
- https://it.nwpu.edu.cn/info/1023/1715.htm
- https://www.hnitns.com/index.php?id=214
- https://nosec.org/m/share/5011.html
---

# 泛微e-office前台远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/-zOzugQtE-CkmfB5YWTbKTQ8pof7loP-nlbg3f_1ogywKL3naHnRv4Q_espaWlcyfZxeIZEefbtrNKmsmHB-xaELoriTTCc) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程代码执行
- **影响产品**：泛微eoffice
- **收录日期**：2024-09-25
- **PoC 状态**：Not yet public

## 描述

该漏洞涉及泛微e-office的多个接口。首先通过对接口/api/attachment/cache-url发送特定请求可实现写入任意缓存，进而通过二维码登录接口/api/auth/qrcode/sign-on可获取管理员的访问令牌。然后对接口/api/attachment/base64/pdf构造特定请求，附加以上获取的访问令牌可实现上传base64编码后的PHAR文件。最后通过对接口/api/photo-album/picture/thumb/get构造恶意请求，实现PHAR反序列化，执行任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/afee0435-c717-4ff8-bb3c-a587485d118a
- https://blog.csdn.net/qq_53003652/article/details/133656975
- http://nic.cqrk.edu.cn/2023_11/28_10/content-42389.html
- https://www.ctfiot.com/140787.html
- https://it.nwpu.edu.cn/info/1023/1715.htm
- https://www.hnitns.com/index.php?id=214
- https://nosec.org/m/share/5011.html
