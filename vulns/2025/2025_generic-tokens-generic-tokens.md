---
title: 'generic-tokens: Generic Tokens'
cve: ''
severity: ''
type: ''
vendor: ''
product: generic-tokens
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/tokens/generic/general-tokens.yaml
biupoc_url: https://poc.biu.life/ti/4pEH3jp-7hoxflPfGO7jeeEwz13AIOZJpivE65JAnqx9-fJDMmEcbGbWqlIVJw
references:
- https://www.etsy.com/market/generic_tokens
- https://boardgamegeekstore.com/products/geekup-bit-set-generic-token-sets-pack-of-10
- https://www.reddit.com/r/dndnext/comments/fgxqjy/generic_dnd_tokens_every_token_you_could_ever/
- https://www.thingsfromthebasement.com/store/p891/Generic_Game_Tokens.html
- https://www.fantasygrounds.com/forums/showthread.php?8102-Generic-Tokens
- https://eurohell-design.com/product-category/generic-token/
- https://www.printables.com/model/209850-generic-dd-tokensgame-pieces-for-creatures
- https://www.etsy.com/market/generic_rpg_tokens
- https://www.scribd.com/document/486678937/144-Generic-Tokens-for-TTRPGs
- https://marketplace.roll20.net/browse/bundle/33380/generic-other-races-tokens-bundle
- https://willyminiatures.com/product/generic-tokens-set/
- https://www.drivethrurpg.com/en/product/284133/144-generic-tokens-for-ttrpgs
- https://makerworld.com/en/models/749396-generic-tokens-for-ttrpg-d-d
---

# generic-tokens: Generic Tokens

> 数据来源：[BiuPoC](https://poc.biu.life/ti/4pEH3jp-7hoxflPfGO7jeeEwz13AIOZJpivE65JAnqx9-fJDMmEcbGbWqlIVJw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **影响产品**：generic-tokens
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

No description available.

## PoC

```yaml
id: generic-tokens

info:
  name: Generic Tokens
  author: nadino,geeknik
  severity: unknown
  metadata:
    max-request: 1
  tags: exposure,token,generic,vuln

http:
  - method: GET
    path:
      - '{{BaseURL}}'

    matchers-condition: and
    matchers:
      - type: dsl
        dsl:
          - regex("TOKEN[\\-|_|A-Z0-9]*(\'|\")?(:|=)(\'|\")?[\\-|_|A-Z0-9]{10}",replace(toupper(body),"",""))
          - regex("API[\\-|_|A-Z0-9]*(\'|\")?(:|=)(\'|\")?[\\-|_|A-Z0-9]{10}",replace(toupper(body),"",""))
          - regex("KEY[\\-|_|A-Z0-9]*(\'|\")?(:|=)(\'|\")?[\\-|_|A-Z0-9]{10}",replace(toupper(body),"",""))
          - regex("SECRET[\\-|_|A-Z0-9]*(\'|\")?(:|=)(\'|\")?[\\-|_|A-Z0-9]{10}",replace(toupper(body),"",""))
          - regex("AUTHORIZATION[\\-|_|A-Z0-9]*(\'|\")?(:|=)(\'|\")?[\\-|_|A-Z0-9]{10}",replace(toupper(body),"",""))
          - regex("PASSWORD[\\-|_|A-Z0-9]*(\'|\")?(:|=)(\'|\")?[\\-|_|A-Z0-9]{10}",replace(toupper(body),"",""))

      - type: regex
        part: body
        regex:
          - '(?i)key(sinternal|up|down|press|boardnavigation|words?|board|ebrow|board_fill|_retry_interval|_fetched|_expiresat|board_shortcuts|s_close|s_previous|s_next|s_zoom|s_play_pause)'
          - '(?i)password(protection|lessauth|requirementsashtmllist|emailnotfoundmessage|label|errormessage|message|_checkemail_title|_newfield_retype|_text_new|login_submit|_has_expired_title|_has_expired_text|_error|_hint|_strength)'
          - '(?i)_(on|fade|init|default|parse|mouse|webgl|calculate|animate|clear|touch)|emit|color|render|stop|start|tostring|mobile|browser|get(highentropy|data|browser|os)'
          - '(?i)(!native)|(.*keybindings)'
          - '(?i)(layout|a)key'
          - '(?i)token_expires_in'
        condition: or
        negative: true

    extractors:
      - type: regex
        part: body
        regex:
          - (T|t)(O|o)(K|k)(E|e)(N|n)[\-|_|A-Za-z0-9]*(\''|")?( )*(:|=)+()*(\''|")?[ 0-9A-Za-z\-_]+(\''|")?
          - (A|a)(P|p)(Ii)[\-|_|A-Za-z0-9]*(\''|")?( )*(:|=)( )*(\''|")?[0-9A-Za-z\-_]+(\''|")?
          - (K|k)(E|e)(Y|y)[\-|_|A-Za-z0-9]*(\''|")?( )*(:|=)( )*(\''|")?[0-9A-Za-z\-_]+(\''|")?
          - (S|s)(E|e)(C|c)(R|r)(E|e)(T|t)[\-|_|A-Za-z0-9]*(\''|")?( )*(:|=)()*(\''|")?[ 0-9A-Za-z\-_]+(\''|")?
          - (A|a)(U|u)(T|t)(H|h)(O|o)(R|r)(I|i)(Z|z)(A|a)(T|t)(I|i)(O|o)(N|n)[\-|_|A-Za-z0-9]*(\''|")?()*(:|=)( )*(\''|")?[ 0-9A-Za-z\-_]+(\''|")?
          - (P|p)(A|a)(S|s)(S|s)(W|w)(O|o)(R|r)(D|d)[\-|_|A-Za-z0-9]*(\''|")?()*(:|=)( )*(\''|")?[ 0-9A-Za-z\-_]+(\''|")?
# digest: 4a0a00473045022100cd6d593567c2864e9699e54a72038ff0f37df4c8dc20be99ebdacb773f56283c022077f0c268faddc4851c6a6bf4f54b486ef3904c73a257b22f1870b8f0ccc9495d:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_generic-tokens-generic-tokens.yaml`](../../pocs/2025/2025_generic-tokens-generic-tokens.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/tokens/generic/general-tokens.yaml
- https://www.etsy.com/market/generic_tokens
- https://boardgamegeekstore.com/products/geekup-bit-set-generic-token-sets-pack-of-10
- https://www.reddit.com/r/dndnext/comments/fgxqjy/generic_dnd_tokens_every_token_you_could_ever/
- https://www.thingsfromthebasement.com/store/p891/Generic_Game_Tokens.html
- https://www.fantasygrounds.com/forums/showthread.php?8102-Generic-Tokens
- https://eurohell-design.com/product-category/generic-token/
- https://www.printables.com/model/209850-generic-dd-tokensgame-pieces-for-creatures
- https://www.etsy.com/market/generic_rpg_tokens
- https://www.scribd.com/document/486678937/144-Generic-Tokens-for-TTRPGs
- https://marketplace.roll20.net/browse/bundle/33380/generic-other-races-tokens-bundle
- https://willyminiatures.com/product/generic-tokens-set/
- https://www.drivethrurpg.com/en/product/284133/144-generic-tokens-for-ttrpgs
- https://makerworld.com/en/models/749396-generic-tokens-for-ttrpg-d-d
