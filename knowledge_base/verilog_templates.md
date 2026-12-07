# Verilog Design Patterns & Cheat Sheet

## 1. D Flip-Flop with Synchronous Reset
```verilog
module d_ff_sync (
    input wire clk,
    input wire reset_n,
    input wire d,
    output reg q
);
    always @(posedge clk) begin
        if (!reset_n) begin
            q <= 1'b0;
        end else begin
            q <= d;
        end
    end
endmodule
```

## 2. 4-Bit Synchronous Up-Counter
```verilog
module counter_4bit (
    input wire clk,
    input wire rst_n,
    input wire enable,
    output reg [3:0] q
);
    always @(posedge clk) begin
        if (!rst_n) begin
            q <= 4'b0000;
        end else if (enable) begin
            q <= q + 1'b1;
        end
    end
endmodule
```

## 3. 2-to-1 Multiplexer
```verilog
module mux_2to1 (
    input wire a,
    input wire b,
    input wire sel,
    output wire y
);
    assign y = (sel) ? b : a;
endmodule
```

## 4. Finite State Machine (FSM) - Moore Machine Example
```verilog
module fsm_example (
    input wire clk,
    input wire rst_n,
    input wire in_signal,
    output reg out_signal
);
    // State encoding
    typedef enum reg [1:0] {
        IDLE = 2'b00,
        S1   = 2'b01,
        S2   = 2'b10
    } state_t;

    state_t current_state, next_state;

    // State memory
    always @(posedge clk or negedge rst_n) begin
        if (!rst_n)
            current_state <= IDLE;
        else
            current_state <= next_state;
    end

    // Next state logic
    always @(*) begin
        case (current_state)
            IDLE: next_state = in_signal ? S1 : IDLE;
            S1:   next_state = S2;
            S2:   next_state = IDLE;
            default: next_state = IDLE;
        endcase
    end

    // Output logic
    always @(*) begin
        out_signal = (current_state == S2);
    end
endmodule
```
